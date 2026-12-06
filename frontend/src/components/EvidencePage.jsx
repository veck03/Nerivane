import { useMemo, useState } from 'react'
import { DatasetResults } from './EvidenceInspector.jsx'
import DatasetCharts from './DatasetCharts.jsx'
import './evidence-page.css'

const routeNames = { data: 'Ocean data', paper: 'Research papers', both: 'Data + papers', none: 'General answer' }

function buildTurns(messages) {
  const turns = []
  let question = ''
  for (const item of messages) {
    if (item.role === 'user') question = item.text
    else if (item.role === 'assistant' && !item.failed && item.messageId != null) turns.push({ message: item, question, number: turns.length + 1 })
  }
  return turns
}


export default function EvidencePage({ messages = [], onBack }) {
  const [tab, setTab] = useState('sources')
  const [citedOnly, setCitedOnly] = useState(false)
  const [copied, setCopied] = useState(false)
  const turns = useMemo(() => buildTurns(messages), [messages])

  const sourcesOf = (turn) => (turn.message.paperSources || []).filter((source) => !citedOnly || source.cited)
  const isDataTurn = (turn) => ['data', 'both'].includes(turn.message.route)
  const visible = turns.filter((turn) => tab === 'sources' ? sourcesOf(turn).length : isDataTurn(turn))

  const uniqueSources = useMemo(() => {
    const seen = new Set()
    return turns.flatMap((turn) => turn.message.paperSources || []).filter((source) => {
      const key = source.reference || source.title
      if (seen.has(key)) return false
      seen.add(key)
      return true
    })
  }, [turns])
  const citedSources = uniqueSources.filter((source) => source.cited)
  const exportSources = citedSources.length ? citedSources : uniqueSources

  async function copyRefs() {
    try {
      await navigator.clipboard.writeText(exportSources.map((source) => source.reference).join('\n'))
      setCopied(true)
      window.setTimeout(() => setCopied(false), 1800)
    } catch { /* clipboard unavailable */ }
  }

  function downloadBibtex() {
    const blob = new Blob([exportSources.map((source) => source.bibtex).join('\n\n')], { type: 'application/x-bibtex;charset=utf-8' })
    const url = URL.createObjectURL(blob)
    const anchor = document.createElement('a')
    anchor.href = url
    anchor.download = 'ocean-research-references.bib'
    anchor.click()
    URL.revokeObjectURL(url)
  }

  const dataCount = turns.filter(isDataTurn).length

  return <div className="evidence-page">
    <header className="ep-header">
      <div>
        <span className="ep-eyebrow">Evidence</span>
        <h2>All evidence in this conversation</h2>
        <p>{turns.length} {turns.length === 1 ? 'answer' : 'answers'} · {uniqueSources.length} unique {uniqueSources.length === 1 ? 'paper' : 'papers'}</p>
      </div>
      <div className="ep-actions">
        {tab === 'sources' && uniqueSources.length > 0 && <>
          <button type="button" onClick={copyRefs}>{copied ? 'Copied' : 'Copy refs'}</button>
          <button type="button" onClick={downloadBibtex}>BibTeX</button>
        </>}
        <button type="button" className="ep-primary" onClick={onBack}>Back to chat</button>
      </div>
    </header>

    <div className="ep-toolbar">
      <div className="ep-tabs" role="tablist" aria-label="Evidence type">
        <button type="button" role="tab" aria-selected={tab === 'sources'} className={tab === 'sources' ? 'is-active' : ''} onClick={() => setTab('sources')}>Sources <span>{uniqueSources.length}</span></button>
        <button type="button" role="tab" aria-selected={tab === 'dataset'} className={tab === 'dataset' ? 'is-active' : ''} onClick={() => setTab('dataset')}>Dataset <span>{dataCount}</span></button>
      </div>
      {tab === 'sources' && <label className="ep-check"><input type="checkbox" checked={citedOnly} onChange={(e) => setCitedOnly(e.target.checked)} /> Cited sources only</label>}
    </div>

    {turns.length === 0 ? <div className="ep-empty"><strong>No evidence yet</strong><p>Ask a question in the assistant and its sources and dataset results will collect here.</p></div> : <div className="ep-layout">
      
      <div className="ep-content">
        {visible.length === 0 && <div className="ep-empty"><strong>{tab === 'sources' ? 'No paper sources' : 'No dataset results'}</strong><p>{tab === 'sources' ? 'No answer has retrieved research papers' + (citedOnly ? ' that were cited.' : ' yet.') : 'No answer has used the ocean dataset yet.'}</p></div>}
        {visible.map((turn) => <section className="ep-turn" id={`ep-turn-${turn.message.messageId}`} key={turn.message.messageId}>
          <div className="ep-turn-head"><span>Q{turn.number}</span><h3>{turn.question}</h3><small>{routeNames[turn.message.route] || turn.message.route}</small></div>
          {tab === 'sources'
            ? sourcesOf(turn).map((source) => {
              const chunks = source.excerpts || []
              const doiHref = source.doi_url || source.paper_url || (source.doi ? `https://doi.org/${source.doi.replace(/^https?:\/\/(dx\.)?doi\.org\//i, '')}` : '')
              return <article className="ep-source" key={source.source_id}>
                <header>
                  <div>
                    <strong>{source.title}</strong>
                    <span>{source.authors || 'Unknown author'}{source.publication_year ? ` · ${source.publication_year}` : ''}</span>
                  </div>
                  <div className="ep-tags">{source.cited && <span className="ep-cited">Cited</span>}<span className="ep-id">{source.source_id}</span></div>
                </header>
                {(source.venue || source.pages?.length > 0) && <p className="ep-meta">{[source.venue, source.pages?.length ? `Pages ${source.pages.join(', ')}` : ''].filter(Boolean).join(' · ')}</p>}
                {source.doi && doiHref && <a className="ep-link" href={doiHref} target="_blank" rel="noreferrer">DOI: {source.doi}</a>}
                {!source.doi && source.paper_url && <a className="ep-link" href={source.paper_url} target="_blank" rel="noreferrer">Open paper</a>}
                {chunks.length > 0
                  ? <div className="ep-chunks">{chunks.map((chunk, index) => <div className="ep-chunk" key={index}>
                    <div className="ep-chunk-head"><span>Retrieved chunk {index + 1}</span>{chunk.page_number != null && <span>Page {chunk.page_number}</span>}</div>
                    <p>{chunk.text}</p>
                  </div>)}</div>
                  : <p className="ep-meta">No retrieved excerpts were returned for this paper.</p>}
              </article>
            })
            : <>
              <DatasetCharts rawDataOutput={turn.message.rawDataOutput} />
              <DatasetResults message={turn.message} />
            </>}
        </section>)}
      </div>
    </div>}
  </div>
}