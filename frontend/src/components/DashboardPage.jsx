import { useEffect, useRef, useState } from 'react'
import './dashboard-page.css'

const sources = [
  { id: 'auto', label: 'Auto' },
  { id: 'papers', label: 'Papers' },
  { id: 'dataset', label: 'Dataset' },
  { id: 'both', label: 'Both' },
]

const starters = [
  {
    tag: 'Papers',
    title: 'Explore scientific literature',
    text: 'Find evidence and methods across indexed research papers.',
    query: 'What do research papers report about ocean temperature profiles?',
    mode: 'papers',
  },
  {
    tag: 'Dataset',
    title: 'Analyze the ocean dataset',
    text: 'Ask for measurements and statistics from the Q1 2020 master dataset.',
    query: 'What is the average sea surface temperature in January 2020?',
    mode: 'dataset',
  },
  {
    tag: 'Papers + Dataset',
    title: 'Compare findings',
    text: 'Bring dataset measurements together with published evidence.',
    query: 'Compare January 2020 sea surface temperature with findings in research papers.',
    mode: 'both',
  },
]

const steps = [
  ['You ask', 'Type a question or pick a starting point.'],
  ['Route', 'Typed questions go to data, paper, both or none.'],
  ['Retrieve', 'Python tools query the Zarr dataset; Qdrant runs hybrid dense and keyword search over papers.'],
  ['Answer', 'One response is written from what was found, with checked citations.'],
  ['Check support', 'Optional. Compares claims with the retrieved evidence.'],
]

const features = [
  ['Page-level citations', 'Claims from papers carry labels like [S1, p. 4], validated against retrieved sources and mapped to stable paper IDs.'],
  ['References to take with you', 'Open paper details and excerpts, follow DOI links, copy references or download BibTeX.'],
  ['Charts from the dataset', 'Monthly means or daily grid-point values are drawn inline as bar or line charts. Missing observations stay as gaps.'],
  ['Claim support check', 'Turn it on to compare an answer’s claims with the evidence. It is a review aid, not proof.'],
]

const Check = () => (
  <svg viewBox="0 0 20 20" width="18" height="18" aria-hidden="true">
    <circle cx="10" cy="10" r="10" fill="#22c55e" />
    <path d="M5.5 10.5l3 3 6-6.5" fill="none" stroke="#0a0a0a" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
  </svg>
)

const Arrow = () => (
  <svg viewBox="0 0 20 20" width="16" height="16" aria-hidden="true">
    <path d="M4 10h11M10.5 5l5 5-5 5" fill="none" stroke="currentColor" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
  </svg>
)

export default function DashboardPage({ onStartResearch, loading = false, navigate }) {
  const [query, setQuery] = useState('')
  const [source, setSource] = useState('auto')
  const textareaRef = useRef(null)

  useEffect(() => {
    const el = textareaRef.current
    if (!el) return
    el.style.height = 'auto'
    el.style.height = `${Math.min(el.scrollHeight, 160)}px`
  }, [query])

  function submit(event) {
    event.preventDefault()
    const trimmed = query.trim()
    if (!trimmed || loading) return
    onStartResearch(trimmed, source === 'auto' ? undefined : source)
    setQuery('')
  }

  return (
    <div className="nv-page">
      {/* Glass navigation */}
      <header className="nv-nav">
        <div className="nv-nav-inner">
          <a className="nv-logo" href="#top">
            <svg viewBox="0 0 24 24" width="26" height="26" aria-hidden="true">
              <path d="M12 2c1.5 3 1.5 5 0 8-1.5-3-1.5-5 0-8zm0 12c1.5 3 1.5 5 0 8-1.5-3-1.5-5 0-8zM2 12c3-1.5 5-1.5 8 0-3 1.5-5 1.5-8 0zm12 0c3-1.5 5-1.5 8 0-3 1.5-5 1.5-8 0z" fill="currentColor" />
            </svg>
            Nerivane
          </a>
          <nav className="nv-links" aria-label="Primary">
            <a href="#starters">Starting points</a>
            <a href="#how">How it works</a>
            <a href="#features">Features</a>
          </nav>
          <a
  className="nv-nav-link"
  href="/research-assistant"
  onClick={(e) => { e.preventDefault(); navigate?.('/research-assistant') }}
>
  Research Assistant
</a>
        </div>
      </header>

      {/* Stage: hero + preview. The chat box is sticky inside this block only. */}
      <main className="nv-stage" id="top">
        <section className="nv-hero">
          <span className="nv-badge">Ocean Research Assistant <b>Q1 2020</b></span>
          <h1>
            Ask one question across <span className="nv-accent">ocean data</span> &amp; research papers
          </h1>
          <p className="nv-lede">
            Nerivane searches indexed papers and the Q1 2020 ocean master dataset, then answers with
            citations you can check.
          </p>
          <ul className="nv-checks">
            <li><Check /> Page-level citations</li>
            <li><Check /> Charts from the dataset</li>
            <li><Check /> Automatic source routing</li>
          </ul>
        </section>

        {/* Preview frame */}
        <section className="nv-frame" aria-label="Example answer">
          <div className="nv-frame-bar">
            <i style={{ background: '#ff5f57' }} /><i style={{ background: '#febc2e' }} /><i style={{ background: '#28c840' }} />
            <span className="nv-url">nerivane · assistant</span>
          </div>
          <div className="nv-frame-body">
            <div className="nv-bubble nv-user">Compare January 2020 sea surface temperature with the papers.</div>
            <div className="nv-route">
              <span>Route</span><code className="on">both</code><code>data</code><code>paper</code><code>none</code>
            </div>
            <div className="nv-bubble nv-answer">
              <p>
                The January mean from the dataset sits within the range reported in the literature
                <em> [S1, p. 4]</em>, with the largest spread in the tropical band <em>[S2, p. 11]</em>.
              </p>
              <svg viewBox="0 0 240 70" className="nv-chart" aria-hidden="true">
                {[28, 40, 34, 52, 46, 58, 44].map((h, i) => (
                  <rect key={i} x={8 + i * 33} y={66 - h} width="22" height={h} rx="4" />
                ))}
              </svg>
            </div>
          </div>
        </section>

        {/* Sticky chat box */}
        <div className="nv-chat-sticky">
          <form className="nv-chat" onSubmit={submit}>
            <label className="nv-sr" htmlFor="nv-query">Research question</label>
            <textarea
              ref={textareaRef}
              id="nv-query"
              rows="2"
              maxLength={3960}
              value={query}
              disabled={loading}
              placeholder="Ask a question across papers and datasets…"
              onChange={(e) => setQuery(e.target.value)}
              onKeyDown={(e) => {
                if (e.key === 'Enter' && !e.shiftKey) {
                  e.preventDefault()
                  e.currentTarget.form?.requestSubmit()
                }
              }}
            />
            <div className="nv-chat-foot">
              <div className="nv-source" role="group" aria-label="Source">
                {sources.map((s) => (
                  <button key={s.id} type="button" aria-pressed={source === s.id} disabled={loading} onClick={() => setSource(s.id)}>
                    {s.label}
                  </button>
                ))}
              </div>
              <button className="nv-send" type="submit" disabled={!query.trim() || loading} aria-label="Ask Nerivane">
                {loading ? <span className="nv-spin" /> : <Arrow />}
              </button>
            </div>
          </form>
        </div>
      </main>

      {/* Next sections */}
      <section className="nv-section" id="starters">
        <h2>Starting points</h2>
        <p className="nv-sub">Each one goes straight to its source and skips the router.</p>
        <div className="nv-grid nv-grid-3">
          {starters.map((s) => (
            <button key={s.title} type="button" className="nv-card nv-starter" disabled={loading} onClick={() => onStartResearch(s.query, s.mode)}>
              <span className="nv-tag">{s.tag}</span>
              <strong>{s.title}</strong>
              <span>{s.text}</span>
              <small>{s.query}</small>
            </button>
          ))}
        </div>
      </section>
      <section className="nv-section" id="how">
        <h2>How Nerivane answers</h2>
        <p className="nv-sub">Your question is routed to the sources it needs, then one answer is written from what was found.</p>
        <ol className="nv-steps">
          {steps.map(([t, d], i) => (
            <li key={t} className="nv-card">
              <span className="nv-num">{i + 1}</span>
              <strong>{t}</strong>
              <span>{d}</span>
            </li>
          ))}
        </ol>
      </section>

      <section className="nv-section" id="features">
        <h2>Answers you can check</h2>
        <p className="nv-sub">Research answers are only useful if you can trace them.</p>
        <div className="nv-grid nv-grid-2">
          {features.map(([t, d]) => (
            <div key={t} className="nv-card">
              <strong>{t}</strong>
              <span>{d}</span>
            </div>
          ))}
        </div>
      </section>

      <footer className="nv-footer">© 2026 Nerivane · Ocean Research Assistant</footer>
    </div>
  )
}