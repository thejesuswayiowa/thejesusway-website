# Project 5:17 paperwork

Source for the house rules packet, the application, and the combined application packet.

## Files
- `scripts/overview.js`: Ministry Overview, House Rules, and Statement of Faith (edit the text here)
- `scripts/application.js`: Residential Program Application
- `scripts/cover.js`: cover page of the combined packet
- `scripts/common.js`: shared styles (Georgia, teal) and helpers
- `scripts/graft.py`: adds the letterhead header/footer and keeps the signature block together
- `scripts/packet.py`: merges cover + house rules + application and renumbers pages "Page X of N"
- `scripts/addfields.py`: adds fillable PDF fields over every ____ line and ☐ box
- `letterhead/The Jesus Way Letterhead.docx`: source of the header/footer artwork

## Rebuild (from a working folder containing the scripts)
1. Unzip the letterhead into `lh/x` (graft.py reads `lh/x/word`).
2. `node overview.js o.docx` then `python3 -I graft.py o.docx "<House rules>.docx" "Resident Acknowledgement and Consent"`
3. `node application.js a.docx` then `python3 -I graft.py a.docx "<Application>.docx" "9. Certification and Release"`
4. `node cover.js c.docx` then `python3 -I graft.py c.docx cover.docx`
5. Convert the three .docx files to PDF with LibreOffice.
6. `python3 -I packet.py cover.pdf "<House rules>.pdf" "<Application>.pdf" packet_plain.pdf`
7. `python3 -I addfields.py packet_plain.pdf packet_fill.pdf`
8. Lock everything except form filling: `qpdf --encrypt "" <random owner pw> 256 --modify=form --extract=y --print=full -- packet_fill.pdf "Project 517 Application Packet.pdf"`
9. Copy the packet to `site/forms/project-517-application-packet.pdf`, and regenerate `src/house-rules.html` from the house rules .docx (pandoc to HTML, stop before "Resident Acknowledgement and Consent", h1→h3, h2→h4).

Finished files live in OneDrive › 03 The Jesus Way › Project 517.
