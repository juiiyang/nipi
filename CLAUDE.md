# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Development Commands

- `npm run dev` - Start development server
- `npm run build` - Build for production
- `npm run preview` - Preview production build
- `npm run check` - Run svelte-check with TypeScript
- `npm run lint` - Run prettier and eslint
- `npm run format` - Format code with prettier
- `npm run test` - Run all tests (unit + e2e)
- `npm run test:unit` - Run vitest unit tests
- `npm run test:e2e` - Run playwright e2e tests

## Database Commands

- `npm run db:push` - Push schema to database
- `npm run db:migrate` - Run database migrations
- `npm run db:studio` - Open Drizzle Studio

## Architecture

This is a SvelteKit application with the following key components:

### Authentication
- Custom session-based auth system in `src/lib/server/auth.ts`
- Uses SHA256 hashed session tokens stored in SQLite
- Session validation handled in `hooks.server.ts` with automatic renewal
- User/session data available in `event.locals` throughout the app

### Database
- Drizzle ORM with SQLite
- Schema defined in `src/lib/server/db/schema.ts`
- Two main tables: `user` (id, username, passwordHash, age) and `session` (id, userId, expiresAt)
- Requires `DATABASE_URL` environment variable

### Internationalization
- Uses Paraglide JS for i18n
- Messages in `messages/` directory for en, es, zh-cn locales
- Middleware in hooks.server.ts handles locale detection
- Generated output in `src/lib/paraglide/`

### UI Framework
- TailwindCSS with DaisyUI components
- MDSvex for markdown support in Svelte files

### Testing
- Vitest for unit tests (client/server split configuration)
- Playwright for e2e tests
- Testing Library for Svelte component testing

### File Structure Notes
- Server-side code in `src/lib/server/`
- Client tests use `.svelte.test.ts` extension
- Server tests use `.test.ts` or `.spec.ts` extension
- Demo pages in `src/routes/demo/` showcase auth and i18n features