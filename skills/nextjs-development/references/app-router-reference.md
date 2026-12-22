# App Router Reference

Confirm details against the documentation for the installed version. Version notes below summarize behavior changes that commonly cause bugs.

## File conventions

| File | Purpose |
|---|---|
| `layout.tsx` | Shared UI that persists across navigation within its segment |
| `page.tsx` | The route's UI; makes the segment publicly routable |
| `loading.tsx` | Instant loading UI (a Suspense boundary for the segment) |
| `error.tsx` | Error boundary for the segment (must be a client component) |
| `global-error.tsx` | Error boundary for the root layout |
| `not-found.tsx` | UI for `notFound()` and unmatched routes |
| `route.ts` | Route handler (HTTP methods) instead of a page |
| `template.tsx` | Like a layout but remounts on navigation |
| `default.tsx` | Fallback for parallel route slots |
| `proxy.ts` (16+) / `middleware.ts` (≤15) | Runs before routes: redirects, rewrites, headers |

Folders: `(group)` organizes without affecting the URL, `[param]` dynamic segment, `[...slug]` catch-all, `@slot` parallel routes, `(.)segment` intercepting routes, `_private` excluded from routing.

## Server and client components

- Server components (default) can be `async`, read data directly, and use secrets. They cannot use state, effects, event handlers, or browser APIs.
- Client components (`'use client'`) can do all of those, and are still server-rendered for the first load, then hydrated.
- A client component can render server components passed in as `children` or other props.
- Context providers are client components; place them as deep as possible.

## Request APIs (Next.js 15+)

`cookies()`, `headers()`, `draftMode()`, and the `params` and `searchParams` props are asynchronous: `await` them. Next.js 15 allowed temporary synchronous access with warnings; Next.js 16 removed it.

```tsx
export default async function Page({ params }: { params: Promise<{ id: string }> }) {
  const { id } = await params
  // ...
}
```

## Caching by version

| Behavior | Next.js 14 | Next.js 15 | Next.js 16 |
|---|---|---|---|
| `fetch` in server components | Cached by default (`force-cache`) | Not cached by default | Not cached by default; opt in with Cache Components |
| `GET` route handlers | Cached by default (static) | Not cached by default | Not cached by default |
| Client router cache for page segments | Reused for a period | `staleTime` 0 for pages by default | Same as 15 unless configured |
| Explicit caching model | `fetch` options, `unstable_cache`, route segment config | Same, plus experimental `use cache` | Cache Components (`cacheComponents: true`): `'use cache'` directive with `cacheLife` and `cacheTag` |

Guidance:

- Decide per data source: how fresh must it be, and what invalidates it?
- After a mutation, invalidate what changed: `revalidatePath`, `revalidateTag`; in Next.js 16 with Cache Components, `updateTag` gives read-your-own-writes inside server actions, and `revalidateTag` takes a cache-life profile argument. Check the exact signatures for your version.
- Never cache responses that depend on cookies, headers, or the current user unless the cache key includes them.
- Test caching with `next build && next start`. `next dev` does not reflect production caching.

## Server actions

```ts
'use server'

import { z } from 'zod'
import { revalidatePath } from 'next/cache'
import { getSession } from '@/lib/auth'   // project-specific
import { db } from '@/lib/db'             // project-specific

const Input = z.object({ title: z.string().trim().min(1).max(200) })

export async function createProject(_prev: unknown, formData: FormData) {
  const session = await getSession()
  if (!session) return { error: 'Please sign in again.' }
  if (!session.permissions.includes('project:create')) return { error: 'You do not have permission to create projects.' }

  const parsed = Input.safeParse({ title: formData.get('title') })
  if (!parsed.success) return { fieldErrors: parsed.error.flatten().fieldErrors }

  await db.project.create({ data: { title: parsed.data.title, ownerId: session.userId } })
  revalidatePath('/projects')
  return { ok: true }
}
```

- Every action is callable directly over HTTP. Authenticate, authorize, and validate inside it.
- Return expected errors as values (for `useActionState`); throw only for unexpected failures.
- Derive identity and ownership from the session, never from form fields.
- Next.js compares the `Origin` and `Host` headers for server actions as CSRF protection; configure `serverActions.allowedOrigins` behind proxies rather than disabling the check.

## Route handlers

- Use for webhooks, third-party callbacks, non-form clients, and streaming responses.
- Validate the request body and query; verify webhook signatures; return correct status codes.

## Proxy and middleware

- Next.js 16 renamed `middleware.ts` to `proxy.ts` (the old name is deprecated). Use the codemod or rename when upgrading.
- Keep it fast and limited to redirects, rewrites, headers, and coarse auth gating. Do authoritative authorization in the data layer.

## Metadata and SEO

- Static `export const metadata` or dynamic `export async function generateMetadata()` per route.
- `app/sitemap.ts`, `app/robots.ts`, and `opengraph-image` files generate those assets.
- Set `metadataBase` so relative Open Graph URLs resolve.

## Static generation

- `generateStaticParams` prerenders dynamic segments at build time.
- `dynamicParams = false` returns 404 for parameters not generated.

## Upgrading

- Use the official codemods (`npx @next/codemod@latest upgrade`) and read the version upgrade guide before changing caching or request API code.
- Next.js 16 uses Turbopack by default for `dev` and `build`; projects with custom webpack configuration need review.
