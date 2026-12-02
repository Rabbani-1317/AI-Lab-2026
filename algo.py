.#Forward Chaining Algorithm
1.# Initialize Knowledge Base (KB).
2. #Check all available rules.
3. Match rule conditions with existing facts.
4. Apply substitution.
5. Generate new facts.
6. Add new facts to KB.
7. Repeat until goal is achieved or no new facts are generated.


# First Order Logic Resolution

**Algorithm:**

1. Convert all given statements into First Order Logic (FOL).

2. Eliminate implications and move negations inward.

3. Convert statement into CNF.

4. Remove Existential quantifiers using Skolemization.

5. Drop universal quantifiers.

6. Negate the query and add it to knowledge base.

7. Apply unification and resolution to derive new clauses.

8. If an empty clause is obtained, the query is proved.

