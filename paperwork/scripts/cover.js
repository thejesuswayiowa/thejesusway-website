const fs = require('fs');
const { newList, d, styles, numbering, P, H1, N, masthead, page } = require('./common');
const { Document, Packer, Paragraph, TextRun, BorderStyle, ShadingType } = d;

const c = [];
c.push(...masthead('Project 5:17: Application Packet', 'Revised November 2026'));
c.push(P('Thank you for your interest in Project 5:17, a ministry of The Jesus Way Ministries. This packet has two parts. Please read the first part carefully before you fill out the second. We want you to know exactly what you are applying to before you apply.'));

c.push(H1('How to Apply'));
newList();
c.push(N('**Read Part 1: Ministry Overview, House Rules, and Statement of Faith.** It explains how the home runs, what is expected of you, and what we believe. Prayerfully decide whether this is a program you want to be part of.'));
c.push(N('**Sign the Resident Acknowledgement and Consent** on the last page of Part 1. Your signature says you have read, understand, and agree to the house rules and guidelines.'));
c.push(N('**Complete Part 2: Residential Program Application.** Answer every question honestly. If a question does not apply, write “N/A.”'));
c.push(N('**Return the entire packet,** including the signed acknowledgement page. Email it to thejesuswayiowa@gmail.com, or upload it at TheJesusWayIowa.com. A counselor or family member may scan or photograph the pages for you.'));

c.push(new Paragraph({
  spacing: { before: 360, after: 360 },
  border: { left: { style: BorderStyle.SINGLE, size: 24, color: 'F2B544', space: 10 } },
  shading: { type: ShadingType.CLEAR, color: 'auto', fill: 'EAF6F6' },
  indent: { left: 200, right: 200 },
  children: [new TextRun({ text: 'Important: ', bold: true }),
    new TextRun('An application will not be considered without a signed Resident Acknowledgement and Consent. Every applicant must read, understand, and agree to the house rules and guidelines before applying.')],
}));

c.push(H1('What Is in This Packet'));
c.push(P('**Part 1:** Ministry Overview, House Rules, and Statement of Faith, ending with the Resident Acknowledgement and Consent'));
c.push(P('**Part 2:** Residential Program Application'));
c.push(P('Questions? Call **712-305-5831** or email **thejesuswayiowa@gmail.com**.', { before: 240 }));

const doc = new Document({
  creator: 'The Jesus Way', title: 'Project 5:17 Application Packet',
  styles: styles(), numbering: numbering(),
  sections: [{ properties: { page }, children: c }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(process.argv[2], b));
