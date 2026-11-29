const fs = require('fs');
const C = require('./common');
const { d, styles, numbering, P, H1, H2, B, pageBreak, masthead, headerFooter, page, line, blank, box } = C;
const { Document, Packer, Paragraph, TextRun } = d;

const c = [];
c.push(...C.masthead('Project 5:17: Residential Program Application', 'Revised November 2026'));

c.push(H2('Before you begin'));
c.push(B('Read the **Project 5:17 Ministry Overview, House Rules, and Statement of Faith** in full, and sign its last page.'));
c.push(B('Answer every question honestly. If a question does not apply to you, write “N/A.” Incomplete applications cannot be reviewed.'));
c.push(B('We are not able to accept men with sexual offenses. Violent charges are considered case by case, so explain any honestly below.'));
c.push(B('Return this application and the signed acknowledgement by email to **thejesuswayiowa@gmail.com**, or have your counselor or parole officer send them. Questions: **712-305-5831**.'));
c.push(B('Acceptance is decided by the program director. A phone interview and a background check may be part of the review, and if you are on parole or probation, your officer must approve the home as your residence.'));

const yn = (q) => new Paragraph({ spacing: { before: 140, after: 40 }, children: [...C.runs(q + '   '), new TextRun(`${box} Yes   ${box} No`)] });
const checks = (q, opts) => new Paragraph({ spacing: { before: 140, after: 40 }, children: [...C.runs(q + '   '), new TextRun(opts.map(o => `${box} ${o}`).join('    '))] });

c.push(H1('1. Applicant Information'));
c.push(line('Full name (first, middle, last):'));
c.push(line('Other names used:'));
c.push(line('Date of birth (mm/dd/yyyy):'));
c.push(line('Iowa DOC number (if any):'));
c.push(line('Current facility or location:'));
c.push(line('Expected release or available date:'));
c.push(line('Phone and/or email where we can reach you or your counselor:'));
c.push(yn('Do you have a state-issued photo ID?'));
c.push(yn('Do you have a driver’s license?'));
c.push(yn('If so, is it suspended or revoked?'));
c.push(checks('Marital status:', ['Single', 'Married', 'Divorced', 'Separated', 'Widowed']));
c.push(yn('Do you have children?'));
c.push(line('If yes, how many and what ages?'));
c.push(yn('Do you pay child support?'));
c.push(line('If yes, how will you keep up with it while in the program?'));
c.push(line('How do you get along with your family?'));
c.push(...blank(1));

c.push(H1('2. Supervision and Legal Status'));
c.push(checks('Current status:', ['Parole', 'Probation', 'Work release', 'None', 'Other']));
c.push(line('County / district of supervision:'));
c.push(line('Parole or probation officer (name and phone):'));
c.push(line('Prison counselor or case manager (name, facility, phone, email):'));
c.push(yn('Do you have any pending charges or open court cases?'));
c.push(line('If yes, county, charge, and court date:'));
c.push(P('**Criminal history.** List your convictions, starting with the most recent. Include the charge, the county or state, and the year.', { para: { spacing: { before: 200, after: 40 } } }));
c.push(...blank(3));
c.push(yn('Have you ever been convicted of a sexual offense?'));
c.push(yn('Are you required to register as a sex offender?'));
c.push(yn('Have you ever been convicted of a violent offense (assault, robbery, weapons, domestic abuse, etc.)?'));
c.push(line('If yes to any of the above, please explain:'));
c.push(...blank(1));

c.push(H1('3. Spiritual Background'));
c.push(checks('Do you believe you are saved?', ['Yes', 'No', 'Unsure']));
c.push(line('Describe your conversion or testimony:'));
c.push(...blank(3));
c.push(line('Describe your present relationship with God:'));
c.push(...blank(2));
c.push(line('Do you attend church or a Bible study now? Where?'));
c.push(line('Why do you want to be part of Project 5:17?'));
c.push(...blank(2));
c.push(line('What do you hope to gain while you are here?'));
c.push(...blank(2));
c.push(yn('Have you read the Statement of Faith, and are you willing to attend church and Bible study as required?'));

c.push(H1('4. Education and Work'));
c.push(yn('Do you have a high school diploma or GED?'));
c.push(yn('If not, would you like to work toward your GED?'));
c.push(line('Trade skills, licenses, or certifications:'));
c.push(line('Jobs you have held (most recent first):'));
c.push(...blank(1));
c.push(yn('Do you have a job lined up in or near Le Mars?'));
c.push(line('If yes, where?'));

c.push(H1('5. Health'));
c.push(yn('Are you taking any prescribed medications?'));
c.push(P('List each medication, the dose, and what it treats. All medications must be approved before arrival and will be kept locked.', { para: { spacing: { before: 120, after: 40 } } }));
c.push(...blank(3));
c.push(yn('Have you been diagnosed with or treated for any mental health condition?'));
c.push(line('If yes, please describe (this does not automatically disqualify you):'));
c.push(...blank(1));
c.push(line('Any physical limitations or medical needs we should know about?'));

c.push(H1('6. Alcohol, Drugs, and Addiction'));
c.push(checks('Which have you struggled with?', ['Alcohol', 'Drugs', 'Gambling', 'Pornography/sexual', 'Other', 'None']));
c.push(line('Drugs of choice and date of last use:'));
c.push(...blank(2));
c.push(line('Treatment or recovery programs completed (name and year):'));
c.push(...blank(1));

c.push(H1('7. Program Dues'));
c.push(P('Program dues are $500 per month ($115 weekly or $230 every two weeks). We ask that the first month ($500) be paid on arrival; this may be adjusted case by case.'));
c.push(checks('How will the first month be covered?', ['Savings', 'Family', 'Church/sponsor', 'Not sure yet']));
c.push(line('Sponsor name and phone (if any):'));

c.push(H1('8. Emergency Contact'));
c.push(line('Name and relationship:'));
c.push(line('Phone:'));
c.push(line('Address:'));
c.push(yn('May we share information with this person if needed?'));

c.push(new Paragraph({ heading: d.HeadingLevel.HEADING_1, pageBreakBefore: true, children: [new TextRun('9. Certification and Release')] }));
c.push(P('By signing below, I certify that:'));
c.push(P(`${box}  I have answered every question in this application honestly and completely.`));
c.push(P(`${box}  I have read the Project 5:17 Ministry Overview, House Rules, and Statement of Faith, understand them, and am willing to follow them.`));
c.push(P(`${box}  I authorize The Jesus Way to run a background check and to speak with my parole or probation officer and prison counselor (if any) about my application and, if accepted, my progress in the program.`));
c.push(P(`${box}  I understand that false or missing information may result in my application being denied or my dismissal from the program.`));
c.push(line('Applicant signature:', { before: 360 }));
c.push(line('Date:'));

c.push(new Paragraph({ spacing: { before: 400, after: 80 }, border: { top: { style: d.BorderStyle.SINGLE, size: 6, color: '999999', space: 8 } },
  keepNext: true, children: [new TextRun({ text: 'For office use only', bold: true, size: 20, color: '555555' })] }));
c.push(line('Received:  ', { before: 80, keep: true }));
c.push(line('Interview date:', { keep: true }));
c.push(line(`Decision:   ${box} Accepted   ${box} Declined   ${box} Waitlist      Start date:`, { keep: true }));
c.push(line('First month:   ' + box + ' Paid   ' + box + ' Arranged   ' + box + ' Waived    Notes:'));

const doc = new Document({
  creator: 'The Jesus Way', title: 'Project 5:17 Residential Program Application',
  styles: styles(), numbering: numbering(),
  sections: [{ properties: { page }, ...headerFooter('Project 5:17: Residential Program Application'), children: c }],
});
Packer.toBuffer(doc).then(b => fs.writeFileSync(process.argv[2], b));
