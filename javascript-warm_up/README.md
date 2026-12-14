# javascript-warm_up

## 0. First constant, first print

- `0-javascript_is_amazing.js`: creates the constant `myVar` and prints it with `console.log`.

## 1. 3 languages

- `1-multi_languages.js`: prints three lines with `console.log`: "C is fun", "Python is cool" and "JavaScript is amazing".

## 2. Arguments

- `2-arguments.js`: prints "No argument", "Argument found" or "Arguments found" depending on the number of arguments, read with `process.argv`.

## 3. Value of my argument

- `3-value_argument.js`: prints the first argument passed to the script with `process.argv[2]`, or "No argument" when there is none.

## 4. Create a sentence

- `4-concat.js`: prints the first two arguments in the format "<first> is <second>" using a template literal, showing `undefined` for missing arguments.

## 5. An Integer

- `5-to_integer.js`: converts the first argument with `parseInt` in base 10 and prints "My number: <n>", or "Not a number" when the result is `NaN`.

## 6. Loop to languages

- `6-multi_languages_loop.js`: stores the three sentences in an array and prints each one with a `for...of` loop and a single `console.log`.

## 7. I love C

- `7-multi_c.js`: converts the first argument with `parseInt`, prints "Missing number of occurrences" when it is `NaN`, and otherwise prints "C is fun" that many times with a `for` loop.

## 8. Square

- `8-square.js`: converts the first argument with `parseInt`, prints "Missing size" when it is `NaN`, and otherwise prints a square of `X` characters with nested `for` loops.

## 9. Add

- `9-add.js`: defines `function add (a, b)` that returns the sum, and prints it with the two arguments converted by `Number`.

## 10. Factorial

- `10-factorial.js`: defines a recursive `factorial` function that returns 1 for `NaN` or values up to 1, and prints the factorial of the first argument converted with `parseInt`.

## 11. Second biggest!

- `11-second_biggest.js`: converts the arguments with `Number`, sorts them from biggest to smallest and prints the second one, or 0 when there are fewer than two arguments.

## 12. Object

- `12-object.js`: changes the `value` property of `myObject` from 12 to 89 with dot notation, then prints the object again.

## 13. Add file

- `13-add.js`: exports `add(a, b)` through `exports.add`, which returns the sum of its two arguments.
