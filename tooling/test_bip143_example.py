"""Regression checks for the signed native P2WPKH example in BIP 143.

Source: https://github.com/bitcoin/bips/blob/24e96e870fffaa257b465ce1f0370c14aac588e8/bip-0143.mediawiki
The input values come from the specification and cannot be read from the
transaction itself. This test does not validate signatures or chain state.
"""
from hashlib import sha256
from io import BytesIO
import unittest


SIGNED_EXAMPLE = bytes.fromhex(
    "01000000000102fff7f7881a8099afa6940d42d1e7f6362bec38171ea3edf433541db4e4ad969f00"
    "000000494830450221008b9d1dc26ba6a9cb62127b02742fa9d754cd3bebf337f7a55d114c8e5cdd"
    "30be022040529b194ba3f9281a99f2b1c0a19c0489bc22ede944ccf4ecbab4cc618ef3ed01eeffff"
    "ffef51e1b804cc89d182d279655c3aa89e815b1b309fe287d9b2b55d57b90ec68a0100000000ffff"
    "ffff02202cb206000000001976a9148280b37df378db99f66f85c95a783a76ac7a6d5988ac909351"
    "0d000000001976a9143bde42dbee7e4dbe6a21b2d50ce2f0167faa815988ac000247304402203609"
    "e17b84f6a7d30c80bfa610b5b4542f32a8a0d5447a12fb1366d7f01cc44a0220573a954c45183315"
    "61406f90300e8f3358f51928d43c212a8caed02de67eebee0121025476c2e83188368da1ff3e292e"
    "7acafcdb3566bb0ad253f62fc70f07aeee635711000000"
)
INPUT_VALUES_SAT = (625_000_000, 600_000_000)


def parse_example(raw):
    """Extract the fields needed for the BIP 143 example checks."""
    stream = BytesIO(raw)

    def read(size):
        data = stream.read(size)
        if len(data) != size:
            raise ValueError("Truncated transaction")
        return data

    def compact_size():
        first = read(1)[0]
        if first < 253:
            return first
        return int.from_bytes(read({253: 2, 254: 4, 255: 8}[first]), "little")

    version = read(4)
    if read(2) != b"\x00\x01":
        raise ValueError("Expected witness serialization")
    base_start = stream.tell()
    inputs = compact_size()
    for _ in range(inputs):
        read(36)
        read(compact_size())
        read(4)
    outputs = []
    for _ in range(compact_size()):
        outputs.append(int.from_bytes(read(8), "little"))
        read(compact_size())
    base_end = stream.tell()
    witness_counts = []
    for _ in range(inputs):
        count = compact_size()
        witness_counts.append(count)
        for _ in range(count):
            read(compact_size())
    locktime = read(4)
    if stream.read():
        raise ValueError("Trailing transaction bytes")
    stripped = version + raw[base_start:base_end] + locktime
    return inputs, outputs, witness_counts, stripped


def display_hash(data):
    return sha256(sha256(data).digest()).digest()[::-1].hex()


class Bip143ExampleTests(unittest.TestCase):
    def test_inputs_outputs_and_fee(self):
        inputs, outputs, witnesses, _ = parse_example(SIGNED_EXAMPLE)
        self.assertEqual(inputs, 2)
        self.assertEqual(outputs, [112_340_000, 223_450_000])
        self.assertEqual(witnesses, [0, 2])
        self.assertEqual(sum(INPUT_VALUES_SAT) - sum(outputs), 889_210_000)

    def test_weight_and_virtual_size(self):
        _, _, _, stripped = parse_example(SIGNED_EXAMPLE)
        self.assertEqual(len(SIGNED_EXAMPLE), 343)
        self.assertEqual(len(stripped), 233)
        weight = 3 * len(stripped) + len(SIGNED_EXAMPLE)
        self.assertEqual(weight, 1042)
        self.assertEqual((weight + 3) // 4, 261)

    def test_transaction_identifiers(self):
        _, _, _, stripped = parse_example(SIGNED_EXAMPLE)
        self.assertEqual(display_hash(stripped), "e8151a2af31c368a35053ddd4bdb285a8595c769a3ad83e0fa02314a602d4609")
        self.assertEqual(display_hash(SIGNED_EXAMPLE), "c36c38370907df2324d9ce9d149d191192f338b37665a82e78e76a12c909b762")

    def test_truncated_example_is_rejected(self):
        with self.assertRaises(ValueError):
            parse_example(SIGNED_EXAMPLE[:-1])


if __name__ == "__main__":
    unittest.main()
