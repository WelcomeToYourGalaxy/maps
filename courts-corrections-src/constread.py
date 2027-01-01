# -*- coding: utf-8 -*-
"""Constitutions read by hand, for countries the Comparative Constitutions Project does not cover or read before the text
was suspended or replaced. Each entry was written from the text now in force; the source is the text itself.
Codes follow the Project: presinoc innocent until proven guilty, miranda silence, speedtri no long delay, pubtri public trial,
debtors no prison for debt, couns a lawyer, counscos paid by the state, habcorp no arbitrary detention, falseimp payment if
jailed by mistake, examwit questioning witnesses, prerel release before trial (1 yes, 2 no); excrim 3 limits on sending people abroad, 98 silent;
votelim_2 1 the vote can be taken away. hr = hours before a judge. appeal True/False. lab True = prison labour excepted from the ban."""
U = 'https://www.constituteproject.org/constitution/'
M = 'https://mjp.univ-perp.fr/constit/'
def e(title, url, hr=None, appeal=False, lab=None, note='', **c):
    d = dict(presinoc=2, miranda=2, speedtri=2, pubtri=2, debtors=2, couns=2, habcorp=1, falseimp=2, examwit=4, prerel=2, excrim=98); d.update(c)
    return dict(ccp=d, hr=hr, con=dict(title=title, url=url, appeal=appeal, lab=lab), note=note)
T = {
 'KAZ': e('Kazakhstan, Constitution of 2026 (Constitute)', U + 'Kazakhstan_2026', lab=True, presinoc=1, miranda=1, couns=1, falseimp=1, excrim=3, votelim_2=1),
 'MLI': e('Mali, Constitution of 2023 (Constitute)', U + 'Mali_2023', hr=48, presinoc=1, speedtri=1, couns=1, counscos=2),
 'GAB': e('Gabon, Constitution of 19 December 2024 (in French)', M + 'ga2024.htm', presinoc=1, prerel=1, excrim=3),
 'GIN': e('Guinea, Constitution of 26 September 2025 (in French)', M + 'gn2025.htm', presinoc=1, speedtri=1, couns=1, counscos=2),
 'SYR': e('Syria, Constitutional Declaration of 13 March 2025 (unofficial translation)', 'https://constitutionnet.org/sites/default/files/2025-03/2025.03.13%20-%20Constitutional%20declaration%20%28English%29.pdf', appeal=True, presinoc=1),
 'NER': e('Niger, Charter of the Refoundation, 26 March 2025 (official gazette, in French)', 'https://itieniger.ne/wp-content/uploads/2025/04/Charte-de-la-Refondation-2025.pdf', presinoc=1, pubtri=1),
 'SDN': e('Sudan, Constitutional Document of 2019, revised 2020 (Constitute)', U + 'Sudan_2020', lab=True, presinoc=1, speedtri=1, pubtri=1, couns=1, counscos=1),
 'MMR': e('Myanmar, Constitution of 2008 (Constitute)', U + 'Myanmar_2015', hr=24, appeal=True, lab=True, pubtri=1, excrim=90, judcrts_4=1),
 'BFA': e('Burkina Faso, Constitution of 1991 as revised in December 2023 (in French)', M + 'bf2024.htm', presinoc=1, pubtri=1, couns=1, counscos=2),
 'TGO': e('Togo, Constitution of 2024 (Constitute)', U + 'Togo_2024', presinoc=1, speedtri=1, pubtri=1, couns=1, counscos=2, excrim=3, judcrts_4=1),
 'NIC': e('Nicaragua, Constitution as rewritten in February 2025 (official gazette, in Spanish)', 'https://faolex.fao.org/docs/pdf/nic127516.pdf', presinoc=1, miranda=1, debtors=1, excrim=3, votelim_2=1),
 'BDI': e('Burundi, Constitution of 2018 (Constitute)', U + 'Burundi_2018', presinoc=1, speedtri=1, pubtri=1, excrim=3),
 'KGZ': e('Kyrgyzstan, Constitution of 2021 (Constitute)', U + 'Kyrgyz_Republic_2021', hr=48, appeal=True, lab=True, presinoc=1, miranda=1, debtors=1, couns=1, counscos=1, falseimp=1, excrim=3),
 'NOR': e('Norway, Constitution of 1814 as revised (Constitute)', U + 'Norway_2016', presinoc=1, speedtri=1, pubtri=1, falseimp=1, votelim_2=1),
 'PSE': e('Palestine, Amended Basic Law of 2003 (Constitute)', U + 'Palestine_2005', presinoc=1, speedtri=1, pubtri=1, couns=1, falseimp=None, judcrts_4=1),
 'SSD': e('South Sudan, Transitional Constitution of 2011 (Constitute)', U + 'South_Sudan_2013', hr=24, appeal=True, lab=True, presinoc=1, speedtri=1, pubtri=1, couns=1, counscos=1, prerel=1, supnom_1=1, supap_1=1),
 'TKM': e('Turkmenistan, Constitution of 2016 (Constitute)', U + 'Turkmenistan_2016', appeal=True, presinoc=1, miranda=1, pubtri=1, couns=1, counscos=1, excrim=3, votelim_2=1, supnom_1=1, supap_1=1),
 'TLS': e('East Timor, Constitution of 2002 (Constitute)', U + 'East_Timor_2002', presinoc=1, pubtri=1, couns=1, counscos=2, falseimp=1, excrim=3, judcrts_4=1),
 'TUN': e('Tunisia, Constitution of 2022 (Constitute)', U + 'Tunisia_2022', presinoc=1, speedtri=1, pubtri=1, couns=1, counscos=1, excrim=3),
 'TUV': e('Tuvalu, Constitution of 2023 (Constitute)', U + 'Tuvalu_2023', appeal=True, lab=True, presinoc=1, miranda=1, speedtri=1, pubtri=1, couns=1, counscos=2, examwit=1, prerel=1, votelim_2=1),
 'UZB': e('Uzbekistan, Constitution of 2023 (Constitute)', U + 'Uzbekistan_2023', hr=48, appeal=True, lab=True, presinoc=1, miranda=1, pubtri=1, couns=1, counscos=1, falseimp=1, examwit=1, excrim=3, votelim_2=1),
}
RAW = ['Rawadari, press release on the Criminal Procedure Code for Courts issued by the Taliban, January 2026', 'https://www.ecoi.net/de/dokument/2137357.html']
IDEAGNB = ['International IDEA, Democracy Tracker, Guinea-Bissau, December 2025', 'https://www.idea.int/democracytracker/report/guinea-bissau/december-2025']
GNBREF = ['Nation, Guinea-Bissau approves new constitution that expands presidential powers, September 2026', 'https://nation.africa/kenya/news/africa/guinea-bissau-approves-new-constitution-that-expands-presidential-powers-5580438']
def S(i): return [T[i]['con']['title'], T[i]['con']['url']]
# who chooses the judges, where the text needs its own words
PICK = {
 'SYR': (['All seven judges of the constitutional court are appointed by the president, alone. That is Article 47 of the declaration Syria has been governed under since March 2025. No parliament, judges\' council or bar association has to agree.',
          'This is the court that decides whether a law, or something the president has done, breaks the constitution. The declaration is meant to last five years. If you are following the drafting of the permanent constitution, the article on this court is worth more of your time than most of the others, because it decides who can enforce the rest.'], [S('SYR')]),
 'NER': (['Niger has been governed since March 2025 by a charter issued by the officers who took power in 2023. Article 69 says there shall be a State Court, and that its members, its powers and the way it works are all to be fixed by order of the president. Article 61 makes the same president the chair of the council that runs the careers of judges.',
          'So the head of the government writes the rules for the highest court and chairs the body that promotes and disciplines its judges. A judge there who rules against the government is ruling against the person who decides on the next posting. The charter says it replaces the constitution until a new one is voted on, and that vote is the time to ask for the two roles to be separated.'], [S('NER')]),
 'MMR': (['The president of Myanmar chooses the Chief Justice and the judges of the Supreme Court. Parliament is asked to approve them, but Article 299 says it has no right to refuse, unless it can prove that somebody lacks the formal qualifications, such as age or years in practice.',
          'So an unsuitable judge with the right diplomas cannot be turned down. Hearings in parliament are still useful for putting a candidate\'s record in public, and people who work on the courts use them for that.'], [S('MMR')]),
 'GAB': (['Judges in Gabon are appointed, moved and disciplined by a council of the judiciary, and under Article 128 of the 2024 constitution the chair of that council is the president of the republic. The minister of justice assists.',
          'A council like this is supposed to keep politicians away from judges\' careers. With the president in the chair, a judge who rules against the government is ruling against the head of the body that decides on the next posting. In many countries the chair is a judge chosen by the other members, and that is a small change to ask for.'], [S('GAB')]),
 'BDI': (['The minister of justice of Burundi proposes the judges of the Supreme Court, the president appoints them, and the Senate approves them. The council of the judiciary is asked only for an opinion. The seven judges of the constitutional court are appointed by the president with the approval of the Senate.',
          'The one body in that chain that knows the candidates\' work as judges is the one whose view does not count. If you want to find out how much weight it carries, ask for the council\'s written opinions on the last few appointments and compare them with who got the job.'], [S('BDI')]),
 'NIC': (['The constitution of Nicaragua was rewritten in February 2025. Article 120 now says that the presidency "coordinates" the judicial organ, along with parliament and the electoral authority. Supreme Court judges are elected by parliament from names put forward by the presidency or by members of parliament.',
          'In most constitutions the courts are a separate power, and a president who told them what to do would be breaking the law. Here the supervision is in the text. If you have a case against any part of the government there, take advice from a human rights lawyer outside the country as well, because the regional human rights bodies may be the only place that will hear it independently.'], [S('NIC')]),
 'GNB': (['Army officers took power in Guinea-Bissau in November 2025 and suspended the constitution. Within ten days they dissolved the Superior Council of the Judiciary, the body that was there to keep politicians out of judges\' careers, and named a new chief prosecutor with wider powers.',
          'In August 2026 voters approved a new constitution that gives the president more power. The main opposition party had called for a boycott. This map has not been able to read the final text yet, so it makes no claim about which rights it protects. The questions to put to it are who now appoints the judges, and who can remove them.'], [IDEAGNB, GNBREF]),
}
# what the constitution leaves out, where there is none in use or the text needs its own words
LEFT = {
 'AFG': (['Afghanistan has no constitution in use. In January 2026 the head of the Taliban signed a criminal code for the courts, with 119 articles, and sent it to judges without announcing it. The Afghan rights group Rawadari obtained a copy. It says the code does not mention a right to a lawyer, a right to stay silent, or compensation for people jailed by mistake, and that it does not fit with treating people as innocent until they are proven guilty.',
          'Article 9 sorts people into four classes. For the same offence a religious scholar is given advice, a member of the elite is summoned and given advice, somebody from the middle class goes to prison, and somebody from the lower class goes to prison and is beaten. Without a constitution there is no higher rule that a judge could use to set any of this aside. Afghanistan joined the main United Nations treaty on civil rights in 1983, and that treaty still applies to whoever governs the country. Groups outside the country use it when they report on individual cases.'], [RAW]),
}
