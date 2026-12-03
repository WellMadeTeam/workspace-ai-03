import mermaid from "mermaid";
import { beforeAll, describe, expect, it } from "vitest";
import { normalizeUsecaseDiagram } from "./normalize-usecase-diagram";

const reportedDiagram = `usecaseDiagram
  actor Customer
  Customer --> (Order)
  Customer --> (Search)
  System --> (Order)
  System --> (Search)`;

async function usecaseData(code: string) {
    const diagram = await mermaid.mermaidAPI.getDiagramFromText(
        normalizeUsecaseDiagram(code),
    );
    // Mermaid's common DiagramDB type omits diagram-specific accessors.
    const db = diagram.db as {
        getData: () => { nodes: unknown[]; edges: unknown[] };
    };
    return db.getData();
}

describe("legacy use case diagrams", () => {
    beforeAll(() => mermaid.initialize({ startOnLoad: false }));

    it.each([
        ["parenthesized declarations", "(Login)", "(Register)", false],
        ["parenthesized declarations and links", "(Login)", "(Register)", true],
        [
            "angle-bracket declarations and links",
            "<<Login>>",
            "<<Register>>",
            true,
        ],
    ])(
        "renders %s with the original aliases and labels",
        async (_, login, register, linked) => {
            const code = `usecaseDiagram
  actor User
  usecase ${login} as UC1
  usecase ${register} as UC2${linked ? "\n  User --> UC1\n  User --> UC2" : ""}`;
            const { nodes, edges } = await usecaseData(code);

            expect(nodes).toEqual(
                expect.arrayContaining([
                    expect.objectContaining({
                        id: "User",
                        shape: "usecaseActor",
                    }),
                    expect.objectContaining({
                        id: "UC1",
                        label: "Login",
                        shape: "usecaseEllipse",
                    }),
                    expect.objectContaining({
                        id: "UC2",
                        label: "Register",
                        shape: "usecaseEllipse",
                    }),
                ]),
            );
            expect(nodes).toHaveLength(3);
            expect(edges).toHaveLength(linked ? 2 : 0);
            if (linked) {
                expect(edges).toEqual(
                    expect.arrayContaining([
                        expect.objectContaining({ start: "User", end: "UC1" }),
                        expect.objectContaining({ start: "User", end: "UC2" }),
                    ]),
                );
            }
        },
    );

    it("repairs aliases under a native header and keeps quoted labels", async () => {
        const { nodes } = await usecaseData(`usecase-beta
actor User
usecase ("Sign in") as UC1
User --> UC1`);

        expect(nodes).toContainEqual(
            expect.objectContaining({ id: "UC1", label: "Sign in" }),
        );
    });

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
