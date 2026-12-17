// app/recipes/page.tsx: recipe box with server-side data access (Next.js server
// components and server actions over a local SQLite file).
import sqlite3 from 'sqlite3';
import { open } from 'sqlite';
import Database from 'better-sqlite3';
import { revalidatePath } from 'next/cache';

type Recipe = { id: number; title: string; minutes: number; course: string };

const SORTABLE = new Set(['title', 'minutes']);
const pantry = new Database('./data/pantry.sqlite');

async function recipeDb() {
  return open({ filename: './data/recipes.sqlite', driver: sqlite3.Database });
}

export async function renameRecipe(id: number, title: string) {
  'use server';
  const db = await recipeDb();
  // ruleid: vygl.typescript.sqlite.query-injection
  await db.run(`UPDATE recipes SET title = '${title}' WHERE id = ${id}`);
  revalidatePath('/recipes');
}

export async function renameRecipeSafely(id: number, title: string) {
  'use server';
  const db = await recipeDb();
  // ok: vygl.typescript.sqlite.query-injection
  await db.run('UPDATE recipes SET title = ? WHERE id = ?', [title, id]);
  revalidatePath('/recipes');
}

export async function forgetIngredient(name: string) {
  'use server';
  // ruleid: vygl.typescript.sqlite.query-injection
  pantry.exec("DELETE FROM ingredients WHERE name = '" + name + "'");
}

async function findBySlug(slug: string): Promise<Recipe | undefined> {
  const db = await recipeDb();
  // ruleid: vygl.typescript.sqlite.query-injection
  return db.get('SELECT id, title, minutes, course FROM recipes WHERE slug = "' + slug + '"');
}

async function findBySlugSafely(slug: string): Promise<Recipe | undefined> {
  const db = await recipeDb();
  // ok: vygl.typescript.sqlite.query-injection
  return db.get('SELECT id, title, minutes, course FROM recipes WHERE slug = ?', slug);
}

export async function ensureSchema() {
  const db = await recipeDb();
  // ok: vygl.typescript.sqlite.query-injection
  await db.exec('CREATE TABLE IF NOT EXISTS recipes (id INTEGER PRIMARY KEY, slug TEXT, title TEXT, minutes INTEGER, course TEXT)');
}

function pantryCount(aisle: string): number {
  // todoruleid: vygl.typescript.sqlite.query-injection
  const row = pantry.prepare(`SELECT COUNT(*) AS n FROM ingredients WHERE aisle = '${aisle}'`).get() as { n: number };
  return row.n;
}

export default async function RecipeList({ searchParams }: { searchParams: { course?: string; sort?: string } }) {
  const db = await recipeDb();
  const course = searchParams.course ?? 'main';
  const sort = SORTABLE.has(searchParams.sort ?? '') ? searchParams.sort : 'title';
  // ruleid: vygl.typescript.sqlite.query-injection
  const recipes: Recipe[] = await db.all("SELECT id, title, minutes, course FROM recipes WHERE course = '" + course + "'");
  // ok: vygl.typescript.sqlite.query-injection
  const quick: Recipe[] = await db.all('SELECT id, title, minutes, course FROM recipes WHERE course = ? AND minutes <= ? ORDER BY minutes', [course, 20]);
  // The ORDER BY column can only be one of the SORTABLE names checked above.
  // todook: vygl.typescript.sqlite.query-injection
  const sorted: Recipe[] = await db.all('SELECT id, title, minutes, course FROM recipes WHERE course = ? ORDER BY ' + sort, [course]);
  const featured = await findBySlugSafely('weeknight-dal');
  const legacy = await findBySlug('tomato-soup');
  return (
    <main>
      <h1>Recipes ({course}, sorted by {sort})</h1>
      {featured && <p>Featured: {featured.title}</p>}
      {legacy && <p>Classic: {legacy.title}</p>}
      <p>Spice shelf: {pantryCount('spices')} items</p>
      <ul>
        {recipes.map((r) => (
          <li key={r.id}>
            {r.title} ({r.minutes} min)
          </li>
        ))}
      </ul>
      <h2>All {course} dishes by {sort}</h2>
      <ol>
        {sorted.map((r) => (
          <li key={r.id}>{r.title}</li>
        ))}
      </ol>
      <h2>Under 20 minutes</h2>
      <ul>
        {quick.map((r) => (
          <li key={r.id}>{r.title}</li>
        ))}
      </ul>
    </main>
  );
}
