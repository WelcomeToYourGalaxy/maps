# -*- coding: utf-8 -*-
"""What each criticism is measured against: somebody else's standard, so that it does not rest on the map's opinion.
Each entry: (treaty key or None, the name of the standard, what it says, link). Every one was read in the text linked.
Treaty keys: iccpr civil and political rights, cat torture, crc children, uncac corruption. Joining years are in data/treaties.json."""
ICC = 'http://hrlibrary.umn.edu/instree/b3ccpr.htm'
GC = lambda n: 'https://documents.un.org/api/symbol/access?s=CCPR/C/GC/%s&l=en' % n
MR = 'https://www.unodc.org/documents/justice-and-prison-reform/Nelson_Mandela_Rules-E-ebook.pdf'
BP = 'http://hrlibrary.umn.edu/instree/i5bpij.htm'
CP = 'the United Nations treaty on civil rights'
def icc(a, says, url=ICC): return ('iccpr', 'Article %s of %s' % (a, CP), says, url)
STD = {
 'arrest': icc('9', 'Nobody may be arrested arbitrarily. Anyone arrested must be told why, taken promptly before a judge, and tried within a reasonable time or released.'),
 'torture': ('cat', 'the United Nations treaty against torture', 'Torture is forbidden without exception, every allegation must be investigated promptly, and a statement obtained by torture may not be used in court (Articles 2, 12 and 15).', 'http://hrlibrary.umn.edu/instree/h2catoc.htm'),
 'deaths': icc('6', 'The United Nations committee that applies this article says a state that locks somebody up takes on the duty to care for their life (General Comment 36, paragraph 25).', GC(36)),
 'death': icc('6', 'Where the death penalty still exists it may be used only for the most serious crimes. The committee that applies the article reads that as killings done on purpose, and says countries should be on the way to abolishing it (General Comment 36).', GC(36)),
 'incommunicado': icc('9', 'Anyone arrested must be taken promptly before a judge. The committee that applies the article says 48 hours is ordinarily enough (General Comment 35, paragraph 33).', GC(35)),
 'admin_det': icc('9', 'Nobody may be locked up arbitrarily, and anyone who is must be able to ask a court to decide whether it is lawful.'),
 'hold': icc('9', 'Anyone arrested must be taken promptly before a judge. The committee that applies the article says 48 hours is ordinarily enough, and that anything longer must be absolutely exceptional (General Comment 35, paragraph 33).', GC(35)),
 'pretrial': icc('9', 'Keeping people in custody while they wait for trial must not be the general rule, and they have a right to be tried within a reasonable time or released.'),
 'auto_remand': icc('9', 'Keeping people in custody while they wait for trial must not be the general rule. The committee that applies the article says it should not be automatic for everyone charged with a certain crime (General Comment 35, paragraph 38).', GC(35)),
 'money_bail': icc('9', 'Keeping people in custody while they wait for trial must not be the general rule.'),
 'lawyer': icc('14', 'Everyone charged with a crime has the right to a lawyer, without payment if they cannot afford one and the interests of justice require it.'),
 'plea': icc('14', 'Nobody may be compelled to confess guilt, and everyone charged has the right to a fair and public hearing.'),
 'conv_rate': icc('14', 'Everyone is presumed innocent until proven guilty. It is for the prosecution to prove the charge beyond reasonable doubt.'),
 'investig': icc('2', 'People whose rights are violated must have an effective remedy. The committee that applies the article says this includes investigating promptly and bringing those responsible to justice (General Comment 31, paragraphs 15 and 18).', 'http://hrlibrary.umn.edu/gencomm/hrcom31.html'),
 'vanish': icc('9', 'Nobody may be locked up arbitrarily, and everyone who is locked up must be able to take it to a court.'),
 'unequal': icc('26', 'Everyone is equal before the law and has a right to its equal protection, without discrimination on any ground.'),
 'costs': icc('14', 'Everyone is equal before the courts. The committee that applies the article says fees that in practice keep people out of court may break it (General Comment 32, paragraph 11).', 'http://hrlibrary.umn.edu/gencomm/hrcom32.html'),
 'jud_capture': icc('14', 'Everyone has the right to a hearing by an independent and impartial court. The committee that applies the article says there are no exceptions to this (General Comment 32, paragraph 19).', 'http://hrlibrary.umn.edu/gencomm/hrcom32.html'),
 'who_picks': (None, 'the United Nations Basic Principles on the Independence of the Judiciary, principle 10', 'Any way of choosing judges must protect against appointments made for improper motives.', BP),
 'jud_elect': (None, 'the United Nations Basic Principles on the Independence of the Judiciary, principles 2 and 10', 'Judges must decide without improper influence, pressure or inducement from any side, and the way they are chosen must protect against improper motives.', BP),
 'jud_bribe': ('uncac', 'Article 11 of the United Nations treaty against corruption', 'Each country must take measures to strengthen integrity and prevent opportunities for corruption among judges.', 'https://www.unodc.org/documents/treaties/UNCAC/Publications/Convention/08-50026_E.pdf'),
 'jud_immunity': (None, 'the United Nations Basic Principles on the Independence of the Judiciary, principles 17 and 18', 'A complaint against a judge must be dealt with quickly and fairly, and judges can be suspended or removed when their behaviour makes them unfit for the job.', BP),
 'special_courts': icc('14', 'It does not forbid trying civilians in military courts, but the committee that applies the article says this should be exceptional, and that the trial must meet every requirement of a fair one (General Comment 32, paragraph 22).', 'http://hrlibrary.umn.edu/gencomm/hrcom32.html'),
 'wrongful': icc('6', 'A death sentence after an unfair trial is an arbitrary killing by the state (General Comment 36, paragraph 41).', GC(36)),
 'promises': icc('14', 'It lists the rights of a person on trial, including to be presumed innocent, to stay silent, to question witnesses, to be tried without undue delay and in public, and to have a conviction reviewed by a higher court.'),
 'comp': icc('14', 'Somebody convicted by mistake must be compensated according to law.'),
 'mand_min': icc('9', 'Nobody may be locked up arbitrarily. The committee that applies the article looks at whether locking somebody up was reasonable, necessary and in proportion (General Comment 35, paragraph 12).', GC(35)),
 'life_nopar': icc('10', 'The essential aim of a prison sentence must be the reform of the prisoner and a return to society.'),
 'stacking': icc('10', 'The essential aim of a prison sentence must be the reform of the prisoner and a return to society.'),
 'oldlaw': icc('15', 'If the law is changed after a crime to give a lighter penalty, the offender must get the benefit of it.'),
 'drugs': (None, 'the United Nations common position on drug policy, agreed by the heads of its agencies in 2018', 'Countries should be helped to use alternatives to conviction and punishment, including no longer treating possession for personal use as a crime.', 'https://unsceb.org/sites/default/files/2021-01/2018%20Nov%20-%20UN%20system%20common%20position%20on%20drug%20policy.pdf'),
 'status_crimes': icc('19', 'Everyone has the right to hold opinions without interference and to freedom of expression.'),
 'gay': icc('17', 'The committee that applies this article ruled in 1994, in Toonen v. Australia, that laws against gay sex in private break it.', 'http://hrlibrary.umn.edu/undocs/html/vws488.htm'),
 'blasph': icc('19', 'The committee that applies the article says laws against disrespect for a religion do not fit with the treaty, except where somebody is calling for hatred or violence (General Comment 34, paragraph 48).', 'http://hrlibrary.umn.edu/gencomm/hrcom34.html'),
 'abort': icc('6', 'The committee that applies the article says countries must allow safe and legal abortion where the life or health of the woman is at risk, or where carrying on would cause her substantial pain or suffering, as after a rape (General Comment 36, paragraph 8).', GC(36)),
 'migrants': icc('9', 'The committee that applies the article says holding people over their papers is not wrong in itself, but it must be reasonable, necessary and in proportion, and reviewed as time goes on (General Comment 35, paragraph 18).', GC(35)),
 'children': ('crc', 'the United Nations treaty on the rights of the child', 'Locking up a child must be a last resort and for the shortest suitable time (Article 37). The committee that applies the treaty encourages countries to set the age for prosecution at 14 or higher (General Comment 24).', 'https://documents.un.org/api/symbol/access?s=CRC/C/GC/24&l=en'),
 'adult_court': ('crc', 'the United Nations treaty on the rights of the child', 'The committee that applies the treaty says the separate system for children must cover everyone who was under 18 at the time of the offence (General Comment 24).', 'https://documents.un.org/api/symbol/access?s=CRC/C/GC/24&l=en'),
 'women': (None, 'the United Nations rules for women prisoners, called the Bangkok Rules', 'They were agreed in 2010. Women should have sentences outside prison wherever possible when they are pregnant or have children who depend on them (Rule 64).', None),
 'race': icc('26', 'Everyone is equal before the law and has a right to its equal protection, without discrimination on any ground.'),
 'corporal': icc('7', 'Nobody may be subjected to cruel, inhuman or degrading punishment. The committee that applies the article says this covers beatings ordered as a punishment for a crime (General Comment 20, paragraph 5).', 'http://hrlibrary.umn.edu/gencomm/hrcom20.htm'),
 'overcrowd': (None, 'Rules 12 and 13 of the United Nations rules for prisoners, called the Mandela Rules', 'Every prisoner should have a cell of their own at night where there are cells, and every place where people sleep must meet the requirements of health, including enough floor space and air.', MR),
 'inspect': (None, 'Rules 83 to 85 of the Mandela Rules', 'Prisons must be inspected by a body independent of the prison service, which can arrive without warning and speak to prisoners in private.', MR),
 'rehab': icc('10', 'The essential aim of a prison sentence must be the reform of the prisoner and a return to society.'),
 'solitary': (None, 'Rules 43 to 45 of the Mandela Rules', 'Being kept alone for more than 15 days in a row is forbidden, and anything shorter is to be a last resort.', MR),
 'sexual': ('cat', 'the United Nations treaty against torture', 'Countries must prevent cruel, inhuman or degrading treatment by officials, or that officials allow (Article 16).', 'http://hrlibrary.umn.edu/instree/h2catoc.htm'),
 'prison_labour': (None, 'Rules 97 to 103 of the Mandela Rules', 'Prisoners may not be held in slavery, work must resemble work outside, and it must be fairly paid.', MR),
 'private_prisons': (None, 'Rules 99 and 100 of the Mandela Rules', 'The interests of prisoners and their training must not come second to making a profit from prison work.', MR),
 'pay_stay': icc('10', 'Everyone locked up must be treated with humanity and respect.'),
 'fines_jail': icc('9', 'Nobody may be locked up arbitrarily. The committee that applies the article looks at whether locking somebody up was reasonable, necessary and in proportion (General Comment 35, paragraph 12).', GC(35)),
 'disenfranch': icc('25', 'Every citizen has the right to vote without unreasonable restrictions. The committee that applies the article says a ban after a conviction must be in proportion to the crime and the sentence, and that people who have not been convicted must be able to vote (General Comment 25, paragraph 14).', 'http://hrlibrary.umn.edu/gencomm/hrcom25.htm'),
}
