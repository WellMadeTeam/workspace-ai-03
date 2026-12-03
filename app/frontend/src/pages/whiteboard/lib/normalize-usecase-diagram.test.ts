import mermaid from "mermaid";
import { describe, expect, it } from "vitest";
import { normalizeUsecaseDiagram } from "./normalize-usecase-diagram";

const reportedDiagram = `usecaseDiagram
  actor Customer
  Customer --> (Order)
  Customer --> (Search)
  System --> (Order)
  System --> (Search)`;

describe("legacy use case diagrams", () => {
    it("makes the reported reply parse as a native use case diagram", async () => {
        await expect(
            mermaid.parse(normalizeUsecaseDiagram(reportedDiagram)),
        ).resolves.toMatchObject({ diagramType: "usecase" });
    });

    it("reuses anonymous nodes and avoids existing identifiers", async () => {
        const code = normalizeUsecaseDiagram(`usecaseDiagram
actor legacy_usecase_0
legacy_usecase_0 --> (Place order)
(Place order) --> (Search)
actor Customer
Customer --> (Place order)`);

        expect(code.match(/legacy_usecase_1\("Place order"\)/g)).toHaveLength(
            3,
        );
        await expect(mermaid.parse(code)).resolves.toMatchObject({
            diagramType: "usecase",
        });
    });

    it("preserves quoted labels, named nodes, and comments", async () => {
        const code = normalizeUsecaseDiagram(`usecaseDiagram
actor Customer("Customer --> (literal)")
Order("Place order")
%% Customer --> (not a node)
Customer --> ("Search catalogue")
Customer --> Order`);

        expect(code).toContain('actor Customer("Customer --> (literal)")');
        expect(code).toContain('Order("Place order")');
        expect(code).toContain("%% Customer --> (not a node)");
        await expect(mermaid.parse(code)).resolves.toMatchObject({
            diagramType: "usecase",
        });
    });

    it.each([
        "flowchart LR\nA(Use case) --> B(Result)",
        "sequenceDiagram\nAlice->>Bob: usecaseDiagram (hello)",
        'usecase-beta\nactor Customer\nCustomer --> Order("Order")',
    ])("leaves other Mermaid source unchanged: %s", async (code) => {
        expect(normalizeUsecaseDiagram(code)).toBe(code);
        await expect(mermaid.parse(code)).resolves.toBeTruthy();
    });

    it("leaves malformed syntax for Mermaid to reject", async () => {
        await expect(
            mermaid.parse(
                normalizeUsecaseDiagram("usecaseDiagram\nCustomer --> (Order"),
            ),
        ).rejects.toThrow();
    });
});
