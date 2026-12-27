import React, { useEffect, useRef, useState } from 'react';
import { createRoot } from 'react-dom/client';
import Markdown from 'react-markdown';
import gfm from 'remark-gfm';
import raw from 'rehype-raw';
import sanitize, { defaultSchema } from 'rehype-sanitize';
import { openUrl } from '@tauri-apps/plugin-opener';
import './style.css';

const base = new URL('./course/', document.baseURI);
const schema = { ...defaultSchema, attributes: { ...defaultSchema.attributes, div: ['dir'] } };
const href = (path, anchor = '') => '#' + path + (anchor ? '#' + encodeURIComponent(anchor) : '');
const fileUrl = path => new URL(path.split('/').map(encodeURIComponent).join('/'), base);
function location() {
  const [path, anchor = ''] = window.location.hash.slice(1).split('#');
  return { path: path || '', anchor: decodeURIComponent(anchor) };
}
function slug(label) {
  return label.toLowerCase().replace(/[^\p{L}\p{M}\p{N}\s_-]/gu, '').trim().replace(/\s/g, '-');
}

function Reader() {
  const [phases, setPhases] = useState([]);
  const [route, setRoute] = useState(location);
  const [page, setPage] = useState(null);
  const [error, setError] = useState('');
  const [filter, setFilter] = useState('');
  const [nav, setNav] = useState(true);
  const content = useRef(null);
  const headings = useRef(new Map());
  headings.current.clear();
  const chapter = phases.flatMap(phase => phase.chapters).find(item =>
    item.pages.some(p => route.path.startsWith(p.path.split('/lessons/')[0] + '/')));
  useEffect(() => {
    const changed = () => setRoute(location());
    window.addEventListener('hashchange', changed);
    fetch(new URL('index.json', base)).then(response => {
      if (!response.ok) throw Error();
      return response.json();
    }).then(data => {
      setPhases(data);
      if (!window.location.hash && data[0]?.chapters[0]) {
        history.replaceState(null, '', href(data[0].chapters[0].pages[0].path));
        changed();
      }
    }).catch(() => setError('فهرست دوره بارگیری نشد.'));
    return () => window.removeEventListener('hashchange', changed);
  }, []);
  useEffect(() => {
    if (!route.path) return;
    const controller = new AbortController();
    setError('');
    fetch(fileUrl(route.path), { signal: controller.signal }).then(response => {
      if (!response.ok) throw Error();
      return response.text();
    }).then(text => { if (/^\s*<!doctype html/i.test(text)) throw Error(); return text; })
      .then(text => setPage({ path: route.path, text }))
      .catch(e => { if (e.name !== 'AbortError') setError('این صفحه در بستهٔ دوره پیدا نشد.'); });
    return () => controller.abort();
  }, [route.path]);
  useEffect(() => {
    if (page?.path !== route.path) return;
    if (!route.anchor) content.current?.scrollTo(0, 0);
    else {
      const root = content.current;
      const candidates = [route.anchor, 'user-content-' + route.anchor];
      const target = Array.from(root.querySelectorAll('[id], [name]')).find(el =>
        candidates.includes(el.id) || candidates.includes(el.getAttribute('name')));
      target?.scrollIntoView();
    }
  }, [page, route]);
  const headingsFor = (path, markdown) => [...markdown.matchAll(/<a\s+(?:name|id)="([a-zA-Z0-9_-]+)"[^>]*><\/a>\s*\n+#{1,3}\s+([^\n]+)/g)]
    .map(([, anchor, title]) => ({ path, anchor, title }));
  const [outlines, setOutlines] = useState({});
  useEffect(() => {
    if (!chapter) return;
    const controller = new AbortController();
    Promise.all(chapter.pages.map(async p => {
      const response = await fetch(fileUrl(p.path), { signal: controller.signal });
      return headingsFor(p.path, await response.text());
    })).then(all => setOutlines(previous => ({ ...previous, [chapter.id]: all.flat() }))).catch(() => {});
    return () => controller.abort();
  }, [chapter]);
  const goExternal = (event, url) => {
    if (!window.__TAURI_INTERNALS__) return;
    event.preventDefault();
    openUrl(url).catch(() => setError('باز کردن پیوند بیرونی ممکن نشد.'));
  };
  function markdownLink({ href: value, id, name, children }) {
    if (!value) return <span id={id || name}>{children}</span>;
    if (/^(https?:|mailto:)/i.test(value)) return <a href={value} target="_blank" rel="noreferrer" onClick={e => goExternal(e, value)}>{children}</a>;
    const url = new URL(value, fileUrl(route.path));
    if (!url.href.startsWith(base.href)) return <span>{children}</span>;
    const path = decodeURIComponent(url.pathname.slice(base.pathname.length));
    const anchor = decodeURIComponent(url.hash.slice(1));
    return /\.md$/i.test(path) ?
      <a href={href(path, anchor)}>{children}</a> :
      <a href={url.href} download>{children}</a>;
  }
  function heading(level) {
    return function Heading({ children }) {
      const label = React.Children.toArray(children).map(child => typeof child === 'string' ? child : '').join('');
      const base = slug(label);
      const count = headings.current.get(base) || 0;
      headings.current.set(base, count + 1);
      const Tag = 'h' + level;
      return <Tag id={count ? base + '-' + count : base}>{children}</Tag>;
    };
  }
  const visible = phases.map(phase => ({ ...phase, chapters: phase.chapters.filter(item =>
    (item.id + ' ' + item.title).toLowerCase().includes(filter.trim().toLowerCase())) })).filter(phase => phase.chapters.length);
  return <div className={'shell' + (nav ? '' : ' collapsed')}>
    <header>
      <button onClick={() => setNav(!nav)} aria-expanded={nav} aria-controls="book-nav">☰ <span>فهرست</span></button>
      <img src={new URL('app-icon.png', base).href} alt="" />
      <strong>آمار پزشکی و زیستی</strong>
      <a href={href('resources/glossary.md')}>واژه‌نامه</a>
      <a href={href('SYLLABUS.md')}>نقشهٔ دوره</a>
    </header>
    <aside id="book-nav" aria-label="فهرست درس‌ها" hidden={!nav}>
      <input type="search" aria-label="جست‌وجوی عنوان ماژول" placeholder="جست‌وجوی ماژول…" value={filter} onChange={e => setFilter(e.target.value)} />
      {visible.map(phase => <details key={phase.number} open={Boolean(filter || phase.chapters.includes(chapter))}>
        <summary>{phase.title}</summary>
        {phase.chapters.map(item => {
          const selected = item === chapter;
          const sections = item.pages.length > 1 ? item.pages : outlines[item.id] || [];
          return <div className="chapter" key={item.id}>
            <a className={selected ? 'current' : ''} aria-current={selected ? 'location' : undefined} href={href(item.pages[0].path)}><b dir="ltr">{item.id}</b> {item.title}</a>
            {selected && sections.map(section => <a key={section.path + section.anchor} className={'section' + (route.path === section.path && route.anchor === (section.anchor || '') ? ' current' : '')} href={href(section.path, section.anchor)}>{section.title}</a>)}
          </div>;
        })}
      </details>)}
      {!visible.length && filter && <p>ماژولی پیدا نشد.</p>}
    </aside>
    <main ref={content} tabIndex={0}>
      <article>
        {chapter && <div className="breadcrumb">{chapter.id} · {chapter.title}</div>}
        {error && <p role="status">{error}</p>}
        {page?.path === route.path && <Markdown remarkPlugins={[gfm]} rehypePlugins={[raw, [sanitize, schema]]} components={{
          a: markdownLink, h1: heading(1), h2: heading(2), h3: heading(3), h4: heading(4), h5: heading(5), h6: heading(6),
          img: ({ src, alt }) => {
            if (!src) return null;
            const url = new URL(src, fileUrl(route.path));
            return url.href.startsWith(base.href) ? <img src={url.href} alt={alt || ''} loading="lazy" /> : <span>{alt}</span>;
          }
        }}>{page.text}</Markdown>}
        {!page && !error && <p>در حال بارگیری درس…</p>}
      </article>
    </main>
  </div>;
}

createRoot(document.getElementById('root')).render(<Reader />);
