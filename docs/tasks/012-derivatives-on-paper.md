# 012 — Derivatives and the chain rule, on paper

> **Milestone:** M2 · **Repo:** A · **Depends on:** — · **Size:** S (1–2 h) · **No code**

## Goal
Compute gradients by hand for small expressions, so the autograd engine automates something you've already done yourself.

## Exercises (write answers in `docs/notes/012-derivatives.md`)
1. Take `f = a × b + c`, with a = 2, b = −3, c = 10. Compute f, then ∂f/∂a, ∂f/∂b and ∂f/∂c.
2. Take `L = (a × b + c)²`, with the same values. Compute ∂L/∂a using the chain rule. Show the intermediate step.
3. Take `y = a × a`. Why is ∂y/∂a = 2a and not just a? Relate it to "a is used twice".
4. Write the derivative of each of: `x + y`, `x × y`, `xⁿ`, `eˣ`, `ln x`, `relu(x)`.
5. Draw the computation graph for exercise 2. At every node, write the value computed going forward and the gradient going backward.

## Done when
- [ ] All five answers are written down. They'll be checked against your engine in tasks 014–017.

## Check your understanding
1. In one sentence: what does ∂L/∂w tell you about weight w?
2. Why do gradients flow *backwards*, from the loss to the inputs?
