# User acceptance tests

## The Tests

| Test | Journey | Status | SPRINT-09 | SPRINT-10 |
| --- | --- | --- | --- | --- |
| [UAT-01](#uat-01) | Query on a shared board | Active | [Not run: review cancelled](../reports/week-09/README.md#deviations) | [Not run: handoff cancelled](../reports/week-10/README.md#deviations) |
| [UAT-02](#uat-02) | Reuse a connected reply | Active | [Not run: review cancelled](../reports/week-09/README.md#deviations) | [Not run: handoff cancelled](../reports/week-10/README.md#deviations) |
| [UAT-03](#uat-03) | Create and share a diagram | Active | [Not run: review cancelled](../reports/week-09/README.md#deviations) | [Not run: handoff cancelled](../reports/week-10/README.md#deviations) |

Neither review took place; there are no run rows or customer result decisions for these sessions.

Use the test account for deployment access as specified in the private Moodle wrapper and open `<production-url>`.
Open the same board link in two separate browser profiles to represent two test members.

## UAT-01

Query on a shared board.

**Status:** Active

**Start state:** Two test members have separate browser sessions and a fresh board on `<production-url>`.

**Steps:** Open the same board in both sessions.
Create an AI block in the first session and submit `Suggest a name for a fictional lunar library.`
After the reply arrives, open the same block in the second session and compare its conversation with the first.
Reload the second session and reopen the block.

**Expected result:** Both members see the submitted query and the same AI reply in the block, including after reload.

| Sprint | Date | Runner | Build | Result | Evidence | DEC-nnn |
| --- | --- | --- | --- | --- | --- | --- |

## UAT-02

Reuse a connected reply.

**Status:** Active

**Start state:** Two test members share a fresh board on `<production-url>` with one AI block whose reply contains the synthetic project code `LUNA-37`.

**Steps:** In the second session, create another AI block and connect the source block to it.
In the new block, submit `What is the project code in the supplied context?`

**Expected result:** The new block receives a reply containing `LUNA-37`, and the first member can read that exchange on the shared board.

| Sprint | Date | Runner | Build | Result | Evidence | DEC-nnn |
| --- | --- | --- | --- | --- | --- | --- |

## UAT-03

Create and share a diagram.

**Status:** Active

**Start state:** Two test members share a fresh board on `<production-url>` with an empty AI block.

**Steps:** Ask the AI block for a fenced Mermaid flowchart with a single arrow from Intake to Review.
On the rendered diagram, choose **Add to board**.
Reload the board in the second session.

**Expected result:** The second member sees the diagram on the board with Intake connected to Review in the requested direction.

| Sprint | Date | Runner | Build | Result | Evidence | DEC-nnn |
| --- | --- | --- | --- | --- | --- | --- |
