# Project Structure

Follow the existing structure of the project first. Use this when a project has no clear convention, or a convention is causing real problems.

## Organize by feature, share by layer

```text
src/
├── app/ or routes/       # Routing entry points; thin: compose features, load data
├── features/
│   ├── invoices/
│   │   ├── components/   # Feature-specific UI
│   │   ├── api/          # Data access for this feature
│   │   ├── hooks/        # or composables/, services/
│   │   ├── model/        # Types, schemas, pure domain logic
│   │   └── index.ts      # Public surface of the feature (optional)
│   └── billing/
├── components/ui/        # Primitives (Button, Dialog, Field), no domain knowledge
├── components/patterns/  # Cross-feature compositions (DataTable, EmptyState)
├── lib/                  # Framework-agnostic utilities, API client, formatting
└── styles/ or tokens/    # Design tokens and global styles
```

Framework conventions take precedence: Next.js `app/`, Nuxt and SvelteKit route directories, and Angular's feature folders all fit this model as the routing layer.

## Rules

- **Colocate.** Keep tests, styles, stories, and helpers next to the code they belong to. Move code to a shared location only when a second feature needs it.
- **Dependencies point inward to shared layers.** Routes → features → shared UI and lib. Shared UI never imports from features; features do not import each other's internals.
- **One public surface per feature** if cross-feature use is common. Import from the feature root, not from deep internal paths.
- **Pure logic is framework-free.** Domain rules, formatting, and validation schemas in `model/` or `lib/` are plain functions that are easy to test and reuse on the server.
- **Server-only code is marked.** Keep modules that use secrets or server APIs in clearly server-only locations, and use the framework's server-only guard where one exists.
- **Avoid `utils` dumping grounds.** Name modules by what they do (`currency.ts`, `dates.ts`).

## Enforcing boundaries

Use lint rules rather than documentation alone when boundaries matter: restricted import paths (`no-restricted-imports`), a boundaries plugin, or path aliases that make violations obvious. Add them only if the team agrees and the project lacks an equivalent.

## Signs the structure needs to change

- Changing one feature regularly requires edits in many unrelated folders.
- Circular imports between features.
- A shared component accumulates feature-specific props.
- New contributors cannot guess where a file lives.

Restructure incrementally, one feature at a time, and only within the agreed scope.
