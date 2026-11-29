const fs = require('fs');
const d = require('docx');
const { Paragraph, TextRun, ImageRun, AlignmentType, HeadingLevel, Header, Footer, PageNumber,
  LevelFormat, BorderStyle, TabStopType, PageBreak } = d;

const LOGO = fs.readFileSync(__dirname + '/ovx/word/media/image1.png');
const FONT = 'Georgia';

function styles() {
  return {
    default: { document: { run: { font: FONT, size: 22 } } },
    paragraphStyles: [
      { id: 'Title', name: 'Title', basedOn: 'Normal', run: { font: FONT, size: 32, bold: true, color: '1D7377' },
        paragraph: { alignment: AlignmentType.CENTER, spacing: { before: 120, after: 120 }, keepNext: true } },
      { id: 'Heading1', name: 'Heading 1', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 28, bold: true, color: '1D7377' },
        paragraph: { spacing: { before: 300, after: 120 }, keepNext: true, outlineLevel: 0 } },
      { id: 'Heading2', name: 'Heading 2', basedOn: 'Normal', next: 'Normal', quickFormat: true,
        run: { font: FONT, size: 23, bold: true },
        paragraph: { spacing: { before: 200, after: 80 }, keepNext: true, outlineLevel: 1 } },
    ],
  };
}

function numbering() {
  return { config: [
    { reference: 'bullets', levels: [{ level: 0, format: LevelFormat.BULLET, text: '•', alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 270 } } } }] },
    { reference: 'nums', levels: [{ level: 0, format: LevelFormat.DECIMAL, text: '%1.', alignment: AlignmentType.LEFT,
      style: { paragraph: { indent: { left: 540, hanging: 360 } } } }] },
  ] };
}

// Parse simple **bold** markup into runs
function runs(text, base = {}) {
  const out = [];
  const parts = text.split(/(\*\*[^*]+\*\*)/);
  for (const p of parts) {
    if (!p) continue;
    if (p.startsWith('**')) out.push(new TextRun({ text: p.slice(2, -2), bold: true, ...base }));
    else out.push(new TextRun({ text: p, ...base }));
  }
  return out;
}

const P = (text, opts = {}) => new Paragraph({ children: runs(text, opts.run || {}), spacing: { after: 120, line: 264 }, ...opts.para });
const H1 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_1, children: [new TextRun(t)] });
const H2 = (t) => new Paragraph({ heading: HeadingLevel.HEADING_2, children: [new TextRun(t)] });
const B = (t) => new Paragraph({ numbering: { reference: 'bullets', level: 0 }, children: runs(t), spacing: { after: 80, line: 264 } });
let LIST=1; const newList=()=>{LIST++;};
const N = (t) => new Paragraph({ numbering: { reference: 'nums', level: 0, instance: LIST }, children: runs(t), spacing: { after: 80, line: 264 } });
const pageBreak = () => new Paragraph({ children: [new PageBreak()] });

function masthead(title, subtitle) {
  const arr = [ new Paragraph({ style: 'Title', children: [new TextRun(title)] }) ];
  if (subtitle) arr.push(new Paragraph({ alignment: AlignmentType.CENTER, spacing: { after: 240 },
    children: [new TextRun({ text: subtitle, italics: true, size: 19, color: '2FA1A6' })] }));
  return arr;
}

function headerFooter(label) { return {}; }

const page = { size: { width: 12240, height: 15840 }, margin: { top: 2700, bottom: 1440, left: 1080, right: 1080, header: 540, footer: 500 } };

// Fill-in line: label then underscores via a right tab with underline leader
function line(label, opts = {}) {
  return new Paragraph({
    spacing: { before: opts.before ?? 160, after: 40 }, keepNext: !!opts.keep,
    tabStops: [{ type: TabStopType.RIGHT, position: 10080, leader: 'underscore' }],
    children: [...runs(label), new TextRun('\t')],
  });
}
function blank(n = 1) {
  const a = [];
  for (let i = 0; i < n; i++) a.push(new Paragraph({ spacing: { before: 200, after: 40 },
    tabStops: [{ type: TabStopType.RIGHT, position: 10080, leader: 'underscore' }], children: [new TextRun('\t')] }));
  return a;
}
const box = '☐';

module.exports = { newList, d, styles, numbering, P, H1, H2, B, N, pageBreak, masthead, headerFooter, page, line, blank, box, runs };
