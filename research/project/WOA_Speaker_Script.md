# WOA Website — Full Speaker Script
### (Read this out loud, word for word or close to it)

---

## 🎬 HERO PAGE
*(website just opened, animated particles visible)*

---

"Hi everyone, I'm presenting **Member 1's contribution** — the **Whale Optimization Algorithm**, or WOA.

For my part of the project, I didn't just implement the algorithm — I also built this **standalone interactive website** that explains everything about WOA visually, so anyone can open this HTML file in a browser and understand how it works, no installation needed.

Let me walk you through it section by section."

*(scroll down slowly)*

---

## 📋 OVERVIEW PAGE

---

"So — **what is WOA?**

The Whale Optimization Algorithm is a **nature-inspired metaheuristic** — that means it's an optimization technique that takes inspiration from animal behaviour in nature rather than using mathematical gradients or derivatives.

It was published in **2016** by two researchers — **Seyedali Mirjalili and Andrew Lewis** — in the journal Advances in Engineering Software.

The type of problem it solves is **continuous optimization** — where you have a fitness function and you want to find the input values that minimize it. It doesn't need the function to be differentiable, it just needs to be able to evaluate it.

What makes WOA stand out is its **simplicity** — it has very few parameters to tune, and it naturally balances between searching new areas and refining the best solution it already found. That balance is called **exploration vs exploitation**, and it's the central challenge of any optimization algorithm."

*(scroll down)*

---

## 🐋 INSPIRATION PAGE
*(animated bubble canvas is visible)*

---

"Now, where does this algorithm actually come from?

WOA is inspired by the hunting behaviour of **humpback whales** — specifically a technique called **bubble-net feeding**.

Here's how it works in nature: a humpback whale dives deep below a school of fish. Then it swims **upward in a shrinking spiral** while releasing air bubbles from its blowhole. Those bubbles rise and form a cylindrical curtain that traps the fish near the surface. Then the whale lunges straight up through the trapped fish with its mouth open.

*(click the bubble canvas to restart animation)*

This animation shows exactly that — you can see the spiral being traced outward, and the bubbles rising. The whale emoji at the centre is waiting to lunge.

What's remarkable is that humpback whales sometimes **coordinate in groups** to do this — multiple whales working together on the same prey, which maps directly to WOA's population of search agents all working toward the same best solution.

The algorithm translates this into **three mathematical operators** — which we'll see on the next section."

*(scroll down)*

---

## 🐾 BEHAVIOURS PAGE — Tab 1: Encircling Prey

---

"WOA models **three distinct hunting behaviours**, and at every iteration, each whale randomly picks one of them.

The first behaviour is called **Encircling Prey**.

This is the **exploitation phase** — when the whale already has a good solution and wants to close in on it.

The idea is simple: every whale knows where the **best solution found so far** is — we call that X-star. The whale moves directly toward it.

The formula first computes **D** — the distance between the whale and the best position, weighted by a random vector C. Then the whale takes a step of size **A times D** toward X-star.

The key here is the **A vector**, which is calculated as 2 times a times r1 minus a — where r1 is random and a decreases from 2 to 0 over the iterations. When a is small, A is small, so the whale takes smaller steps and converges tightly around the best solution.

*(point to the animation canvas on the right — whales spiralling inward)*

You can see in this animation — the circles are shrinking, the whales are circling closer and closer to the gold star at the centre."

---

## 🐾 BEHAVIOURS PAGE — Tab 2: Spiral Bubble-Net

*(click the Spiral tab)*

---

"The second behaviour is the **Spiral Bubble-Net** — this is WOA's signature move.

This is still **exploitation** — but from a completely different direction.

Instead of moving in a straight line toward the best solution, the whale follows a **logarithmic spiral path** around it. This is directly modelling that bubble-net spiral we saw in the biology section.

The formula uses **e to the power of b times l**, multiplied by cosine of 2 pi l. Here l is a random number between minus 1 and 1, so the whale can land anywhere along the spiral — sometimes close to the best position, sometimes further away.

The b parameter controls the **shape** of the spiral — it's set to 1 by default.

Why is this useful? Because pure encircling can miss solutions that are slightly off-axis. The spiral path covers the **surrounding space** around the best solution from multiple angles, catching optima that straight-line approaches would miss.

*(point at animation — whale tracing the spiral curve)*"

---

## 🐾 BEHAVIOURS PAGE — Tab 3: Random Search

*(click the Random Search tab)*

---

"The third behaviour is **Random Search** — and this is the **exploration phase**.

This fires when the absolute value of A is greater than or equal to 1. When that happens, the whale completely ignores the best solution and instead picks a **random whale** from the population and moves toward that instead.

Why? Because if every whale always moved toward the best-known solution, the whole population would collapse to one point very quickly and get stuck in a **local minimum** — a solution that looks good locally but isn't the global best.

Random Search forces the algorithm to keep **exploring new areas** of the search space. It's the mechanism that stops premature convergence.

*(point at animation — the whale moving away from the gold star toward the random purple R agent)*

You can see here — the gold star in the corner is being ignored, and the whale is moving toward the randomly selected agent instead."

*(scroll down)*

---

## 🧮 ALGORITHM PAGE

---

"Now let's look at how all three behaviours tie together in the actual algorithm.

*(point to pseudocode)*

The algorithm starts by **randomly initialising** N whales across the search space, evaluating the fitness of each one, and finding X-star — the best position.

Then it runs for T iterations. At each iteration, the first thing it does is update **a** — the convergence parameter. a starts at 2 and decreases linearly to 0. This single parameter controls the entire behaviour of the algorithm automatically.

For each whale, it generates fresh random vectors, computes A and C, and picks a random probability p.

- If p is less than 0.5 and |A| is less than 1 → **encircle**
- If p is less than 0.5 and |A| is greater than 1 → **random search**
- If p is 0.5 or more → **spiral**

After updating, it clips all positions to the search bounds, re-evaluates fitness, and updates X-star if anything improved.

*(point to flow diagram)*

The flow diagram on the right shows this decision tree visually — you can trace any whale's path through it.

What's elegant about this design is that **no manual switching is needed**. Early on when a is close to 2, A tends to be large, so random search fires often → exploration. Late on when a is near 0, A is small, so encircling fires often → exploitation. The transition happens automatically."

*(scroll to parameter grid)*

"The six key parameters are shown here. The most important ones are **a** — which drives the whole exploration-exploitation tradeoff — and **p** — the coin flip that switches between spiral and the other two behaviours."

*(scroll down)*

---

## 🎮 LIVE DEMO PAGE

*(click Start button)*

---

"This is the **live simulation** — the actual WOA algorithm running in JavaScript right here in the browser, on a 2-dimensional Sphere function.

The **gold star** at the centre is the global optimum — the point where x1 and x2 are both zero and fitness is zero.

Each **blue-green dot** is a whale. The **red diamond** marks the best position the algorithm has found so far.

The background is a **contour heatmap** — darker green means lower fitness, so the gold star at the darkest point is where everyone wants to get to.

*(let it run for a few seconds)*

Watch the **convergence graph** on the right — that's plotting the best fitness at each iteration. You can see it drops sharply at first as the whales quickly find better regions, then slows as they converge.

*(point to Phase stat)*

The Phase indicator shows which behaviour is dominating right now. Early on you'll see **Random Search** firing more — the whales are exploring. As iterations increase it shifts to **Encircling** and **Spiral** — they're converging.

*(let it finish or near finish)*

By the end, the red diamond has essentially reached the gold star — fitness close to zero. Sphere is WOA's strongest function."

*(scroll down)*

---

## 📊 RESULTS PAGE

---

"We tested WOA on **four standard benchmark functions**, each representing a different type of challenge for an optimizer.

*(point to table)*

**Sphere** — the simplest one, a smooth convex bowl. WOA nails it — best fitness of around 10 to the minus 82. Essentially perfect.

**Ackley** — deceptive multimodal landscape with one narrow global minimum surrounded by thousands of local ones. WOA still performs very well here — around 10 to the minus 15.

**Rastrigin** — highly multimodal, many local minima arranged in a grid pattern. This is harder. The average fitness across 30 runs is around 12.4 — meaning the algorithm sometimes gets trapped. This is a known limitation of WOA on heavily multimodal functions.

**Rosenbrock** — the banana function. A single narrow curved valley leading to the minimum. WOA finds it but not always precisely — average around 134. The valley is so narrow that it requires very fine movements.

*(pause)*

These results are honest — WOA is not perfect on everything. The comparison with GWO on the dashboard shows which algorithm performs better on which function, and that's the point of a comparative study."

*(scroll to benchmark cards)*

"These four cards give a quick visual summary of each function's formula and shape, so you can see why some are harder than others."

*(scroll down)*

---

## 💻 CODE PAGE

*(click Usage tab)*

---

"Finally, the implementation.

WOA is a clean Python class with just **NumPy** as the only dependency. Here's how you use it —

You define any fitness function you want to minimize. You create a WOA instance, pass in the function, the dimension, the bounds, the population size, number of iterations, and a random seed for reproducibility. Then you call optimize and it returns three things — the best position found, its fitness value, and the full convergence history.

*(click WOA Class tab)*

The class itself — this is the core loop. You can see the **three if-else branches** directly matching the three behaviours we walked through — encircle, random search, spiral. No black box here, every line maps to a concept.

*(click Animation tab)*

The animation module wraps the algorithm and generates a **matplotlib animation** showing the whales moving through the 2D search space iteration by iteration. That's what produces the GIF used in the Streamlit dashboard.

*(point to file list)*

Two files total — the core algorithm and the animation generator. Simple, clean, reusable."

---

## 🏁 CLOSING

---

"So to wrap up — Member 1's contribution covers the full WOA implementation end to end.

The **algorithm** handles any continuous optimization problem you throw at it. The **animation** makes it visual and intuitive. And this **website** explains every piece of it — the biology, the math, the code — interactively, without needing any server or installation.

Thank you."

---

## ⏱ Timing Guide
| Section | Time |
|---|---|
| Hero | 30 sec |
| Overview | 1 min |
| Inspiration + canvas | 1.5 min |
| Behaviours (3 tabs) | 3 min |
| Algorithm + pseudocode | 2 min |
| Live demo | 2 min |
| Results | 1.5 min |
| Code tabs | 1 min |
| Closing | 30 sec |
| **Total** | **~13 min** |
