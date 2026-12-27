import { cp, mkdir, readdir, readFile, rm, writeFile } from 'node:fs/promises';
import { basename, join } from 'node:path';
import { fileURLToPath } from 'node:url';

const root = fileURLToPath(new URL('../..', import.meta.url));
const output = join(root, 'desktop/public/course');
await rm(output, { recursive: true, force: true });
await mkdir(output, { recursive: true });
const folderOptions = { withFileTypes: true };
const phases = (await readdir(root, folderOptions))
  .filter(entry => entry.isDirectory() && /^phase-\d+-/.test(entry.name))
  .map(entry => entry.name).sort((a, b) => Number(a.split('-')[1]) - Number(b.split('-')[1]));
const syllabus = await readFile(join(root, 'SYLLABUS.md'), 'utf8');
const titles = new Map([...syllabus.matchAll(/^\|\s*((?:M|P)\d+)\s*\|\s*\*\*(.*?)\*\*/gm)].map(([, id, title]) => [id, title]));
const phaseTitles = new Map([...syllabus.matchAll(/^## فاز\s+([0-9۰-۹]+)\s+—\s+(.*)$/gm)].map(([, number, title]) => [Number(number.replace(/[۰-۹]/g, d => '۰۱۲۳۴۵۶۷۸۹'.indexOf(d))), title]));
const manifest = [];
for (const phase of phases) {
  await cp(join(root, phase), join(output, phase), { recursive: true, filter: path => !/^(?:\.|__pycache__$)/.test(basename(path)) });
  const chapters = [];
  for (const entry of (await readdir(join(root, phase), folderOptions)).sort((a, b) => a.name.localeCompare(b.name))) {
    if (!entry.isDirectory() || !/^[MP]\d+-/.test(entry.name)) continue;
    const directory = `${phase}/${entry.name}`;
    const id = entry.name.split('-')[0];
    const files = await readdir(join(root, directory, 'lessons')).catch(error => {
      if (error.code === 'ENOENT') return [];
      throw error;
    });
    const numbered = files.filter(file => /^L\d.*\.md$/.test(file)).sort();
    const lessons = files.includes('advanced') ? [...numbered, `advanced/${id}-advanced.md`] : files.includes('README.md') ? ['README.md'] : numbered;
    const pages = [];
    for (const file of lessons) {
      const path = `${directory}/lessons/${file}`;
      const content = await readFile(join(root, path), 'utf8');
      const heading = content.match(/^# (.+)$/m)?.[1];
      pages.push({ path, title: heading || file });
    }
    if (pages.length) chapters.push({ id, title: titles.get(id) || pages[0].title, pages });
  }
  const number = Number(phase.split('-')[1]);
  if (chapters.length) manifest.push({ number, title: phaseTitles.get(number) || `فاز ${number}`, chapters });
}
for (const name of ['resources', 'tracks']) await cp(join(root, name), join(output, name), { recursive: true });
for (const name of ['README.md', 'SYLLABUS.md']) await cp(join(root, name), join(output, name));
await cp(join(root, 'desktop/assets/app-icon.png'), join(output, 'app-icon.png'));
await writeFile(join(output, 'index.json'), JSON.stringify(manifest));
