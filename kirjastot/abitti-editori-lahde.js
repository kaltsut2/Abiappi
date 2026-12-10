/* Abiapin kääre YTL:n rich-text-editorille: sama editori kuin Abitissa ja
   Limesissä. Kaavat ladotaan MathJaxilla SVG-data-URLeiksi, jolloin palvelinta
   ei tarvita – rich-text-editor hakisi oletuksena /math.svg?latex=... */
import '@digabi/mathquill/build/mathquill.css'
import React from 'react'
import { createRoot } from 'react-dom/client'
import RichTextEditor from 'rich-text-editor'
import { mathjax } from 'mathjax-full/js/mathjax.js'
import { TeX } from 'mathjax-full/js/input/tex.js'
import { SVG } from 'mathjax-full/js/output/svg.js'
import { browserAdaptor } from 'mathjax-full/js/adaptors/browserAdaptor.js'
import { RegisterHTMLHandler } from 'mathjax-full/js/handlers/html.js'
import { AllPackages } from 'mathjax-full/js/input/tex/AllPackages.js'

const adaptor = browserAdaptor()
RegisterHTMLHandler(adaptor)
const doc = mathjax.document('', {
  InputJax: new TeX({ packages: AllPackages }),
  OutputJax: new SVG({ fontCache: 'local' }),
})

const valimuisti = new Map()
function latexSvg(latex) {
  if (valimuisti.has(latex)) return valimuisti.get(latex)
  let svg
  try {
    const solmu = doc.convert(latex, { display: true })
    svg = adaptor.innerHTML(solmu)
    if (!svg.includes('xmlns=')) {
      svg = svg.replace('<svg', '<svg xmlns="http://www.w3.org/2000/svg"')
    }
  } catch {
    svg = '<svg xmlns="http://www.w3.org/2000/svg" width="110" height="20">'
        + '<text x="0" y="15" fill="#c00" font-size="13">LaTeX-virhe</text></svg>'
  }
  const url = `data:image/svg+xml;charset=utf-8,${encodeURIComponent(svg)}`
  valimuisti.set(latex, url)
  return url
}

window.AbittiEditori = {
  latexSvg,
  liita(kohde, { alkuarvo = '', onMuutos, tyokalupalkki } = {}) {
    const root = createRoot(kohde)
    root.render(React.createElement(RichTextEditor, {
      initialValue: alkuarvo,
      language: 'FI',
      toolbarRoot: tyokalupalkki,
      onValueChange: (vastaus) => onMuutos && onMuutos(vastaus),
      onLatexUpdate: (img, latex) => {
        img.setAttribute('src', latexSvg(latex))
        img.setAttribute('alt', latex)
      },
    }))
    return () => root.unmount()
  },
}
