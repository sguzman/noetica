# The Formal and Informal History of JavaScript, 1995–2025

## 1. Origins

JavaScript emerged for browser scripting in the 1990s. Standardization through Ecma produced the ECMAScript language specification. Browser APIs are defined separately.

## 2. Browser programming

Asynchronous requests and DOM updates enabled richer interfaces. JSON and library ecosystems reduced some portability work. The term AJAX covers a pattern rather than a single language feature.

## 3. Engines and servers

Optimizing engines and server runtimes expanded the contexts in which JavaScript ran. Engine performance depends on workloads and implementation details.

## 4. Modules and modern syntax

ECMAScript 2015 introduced standardized modules and other syntax changes. Browser and server adoption occurred over time. CommonJS and ES modules have different loading semantics.

## 5. Frameworks

AngularJS and React offered different approaches to interface composition and state. Comparisons depend on version, application architecture and the surrounding tooling.

## 6. Types and tooling

TypeScript adds a type system and compilation tooling to JavaScript workflows. Bundlers and development servers address packaging and iteration. Their output and compatibility depend on configuration.

## 7. Async functions

Promises represent eventual completion. Async functions return promises, and await suspends execution of the async function until the awaited value settles. Proposal stages and edition inclusion should be dated separately.

## 8. Limits

Ecma editions establish language features. Runtime support and ecosystem popularity require independent evidence. The legacy timeline and bibliography need a full version-by-version audit.

## References and limits

- https://tc39.es/ecma262/
- https://ecma-international.org/publications-and-standards/standards/ecma-262/
- [Legacy report and bibliography](https://github.com/sguzman/ai-research-reports/blob/a9134946bc2cbccaff76187f1ce0e8b35dab83ea/data/md/javascript-history/main.md)

Ecma's ECMA-262 record and TC39 living specification checked. Release chronology and framework adoption claims remain unverified.

## Dated specification review — 2027-01-01

AI-assisted review of selected Ecma editions. Browser APIs and runtime adoption require separate evidence.

| ID | Status | Evidence | Scope | Assumption | Objection | Limitation |
| --- | --- | --- | --- | --- | --- | --- |
| ART-0092-C01 | supported | [ECMA-262 sixth edition](https://262.ecma-international.org/6.0/) identifies ECMAScript 2015 and specifies module syntax and semantics. | Language edition | The edition defines language-level behavior. | Host environments determine parts of loading and resolution. | No browser or server release dates were verified. |
| ART-0092-C02 | supported | [ECMAScript 2017](https://262.ecma-international.org/8.0/) specifies async functions. | Language edition | Async functions return promises and await operates within the specified evaluation rules. | A promise can reject, and awaiting can resume by throwing. | Transpiler behavior and adoption were not tested. |
| ART-0092-C03 | supported | The [Ecma standard record](https://ecma-international.org/publications-and-standards/standards/ecma-262/) lists distinct editions. | Edition history | A published edition is a specification milestone. | Publication does not establish runtime performance or availability. | Framework popularity and release chronology remain unverified. |
| ART-0092-C04 | supported | The [ECMAScript 2017 specification](https://262.ecma-international.org/8.0/) defines async function and await evaluation. | Example control flow | The awaited promise is already fulfilled and the program runs without intervening application code. | Rejection follows the throw path and can be caught inside the function. | Host scheduling and transpiler behavior are outside this example. |

## An asynchronous evaluation example — 2027-01-02

Consider this small program in an ordinary JavaScript execution environment.

```javascript
async function readValue() {
  console.log("inside");
  const value = await Promise.resolve(7);
  console.log("resumed", value);
  return value + 1;
}
const result = readValue();
console.log("outside");
result.then(value => console.log("result", value));
```

The synchronous call prints `inside`, then control returns to the caller and prints `outside`. The continuation prints `resumed 7`, and the fulfillment handler prints `result 8`. If the awaited promise rejects, evaluation resumes with a throw at the await point. Without a matching handler, the async function's returned promise rejects. These observations concern this example and do not specify the ordering of arbitrary host tasks.

