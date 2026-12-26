# Burifolio

Personal site for Aarsh Padia, built with SvelteKit, mdsvex, and Tailwind CSS.

## Development

Install dependencies and start the dev server:

```sh
bun install
bun run dev
```

## Quality Checks

Run the main project checks:

```sh
bun run check
bun run lint
bun run build
```

SvelteKit 3 and MDsveX share the Vite config. Set `PUBLIC_SITE_URL` before building to override the
canonical URL baked into the prerendered pages.

`bun run check` uses TypeScript 7 via `@typescript/native`. Keep TypeScript 6 installed alongside
it until typescript-eslint supports the new compiler API. The selector parser override replaces
the older version pinned by Tailwind Typography.
