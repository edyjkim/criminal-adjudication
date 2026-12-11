L1, L2, L3, L4, L5, L6 = [f"u3-l{i}" for i in range(1, 7)]
def P(pages, extra=""): return f"Written from the packet text (Unit 3 pp. {pages}){extra}."
def br(name, basis, *f): return dict(name=name, basis=basis, f=list(f))
def C(k, g, t, m, s, src, line, briefs=None): return dict(k=k, g=g, t=t, m=m, s=s, src=src, line=line, briefs=briefs or [k])
def N(k, g, t, m, s, src, line, html): return dict(k=k, g=g, t=t, m=m, s=s, src=src, line=line, html=html)

B = {}
B["betts"] = br("<i>Betts v. Brady</i>", P("263–265", "; Class 12 also covered it"),
 "316 U.S. 455 (1942), U.S. Supreme Court. Opinion by Justice Roberts. Justice Black (joined by Douglas and Murphy) dissented.",
 "Betts, an indigent farm worker, was charged with robbery in Maryland. He asked for a lawyer and was refused because the county appointed counsel only in murder and rape cases. He represented himself at a bench trial, presented an alibi, and was convicted.",
 "Habeas corpus was denied by the Maryland courts.",
 "Does the Fourteenth Amendment require states to appoint counsel for every indigent felony defendant?",
 "Betts: the right to counsel is fundamental. Maryland: states have never uniformly required appointed counsel.",
 "Due process does not require appointed counsel in every state felony case. Counsel is required only when \"special circumstances\" (such as illiteracy, youth, or a complex case) make trial without a lawyer fundamentally unfair.",
 "Betts had no right to appointed counsel.",
 "Historically, states did not treat appointed counsel as fundamental. Betts was of ordinary intelligence, and the case was a simple factual dispute over an alibi.",
 "Affirmed.", "None.",
 "Justice Black: the Fourteenth Amendment makes the Sixth Amendment binding on the states, and no one should be deprived of counsel because of poverty.",
 "Applied unevenly (state courts found special circumstances in few cases; the Supreme Court in most it reviewed). Overruled by <i>Gideon</i> (1963).")
B["gideon"] = br("<i>Gideon v. Wainwright</i>", P("266–267", "; Class 12 also covered it"),
 "372 U.S. 335 (1963), U.S. Supreme Court. Opinion by Justice Black. Justices Douglas, Clark and Harlan concurred.",
 "Gideon was charged in Florida with breaking and entering a poolroom, a felony. He asked for a lawyer and was refused because Florida appointed counsel only in capital cases. He defended himself and was sentenced to five years. He filed a handwritten petition from prison.",
 "The Florida Supreme Court denied habeas corpus. The Supreme Court appointed Abe Fortas to argue for Gideon.",
 "Should <i>Betts v. Brady</i> be overruled?",
 "Gideon: a fair trial is impossible without counsel. Florida (supported by two states, opposed by 22 that filed for Gideon): <i>Betts</i> should stand.",
 "The Sixth Amendment right to counsel is fundamental and is incorporated against the states. A state must appoint counsel for an indigent defendant charged with a felony.",
 "<i>Betts</i> was overruled.",
 "\"Lawyers in criminal courts are necessities, not luxuries.\" Governments spend heavily to prosecute, and wealthy defendants hire the best lawyers they can. <i>Betts</i> departed from <i>Powell</i> and earlier precedent.",
 "Reversed and remanded.", "New trial. With a lawyer, Gideon was acquitted.",
 "Justice Harlan concurred: <i>Betts</i> had already been eroded, and incorporation should not mean jot-for-jot application.",
 "Extended to misdemeanors resulting in imprisonment (<i>Argersinger</i> 1972; <i>Scott</i> 1979; <i>Shelton</i> 2002). Its promise remains unfulfilled in practice (<i>Hurrell-Harring</i>).")
B["douglas"] = br("<i>Douglas v. California</i>", P("268–269"),
 "372 U.S. 353 (1963), U.S. Supreme Court. Opinion by Justice Douglas. Justices Clark and Harlan dissented.",
 "Two indigent defendants convicted of felonies asked for counsel on their first appeal, which California granted as of right. Under state rules, the appellate court reviewed the record and denied counsel because it found no merit.",
 "Convictions affirmed without counsel.",
 "Must a state appoint counsel for an indigent defendant's first appeal as of right?",
 "Defendants: the rich get a lawyer's help on appeal while the poor get a judge's paper review. California: the court screened the record.",
 "When a state provides a first appeal as of right, the Equal Protection (and Due Process) Clause requires appointed counsel for indigents.",
 "The denial of counsel was unconstitutional.",
 "Where the merits of the one appeal of right are decided without counsel for the poor, while the rich have lawyers, an \"unconstitutional line has been drawn between rich and poor.\"",
 "Vacated.", "New appeal with counsel.",
 "Justice Harlan dissented: the state need not equalize economic differences. Justice Clark called it a \"new fetish for indigency.\"",
 "Limited by <i>Ross v. Moffitt</i> (discretionary appeals); extended by <i>Halbert</i>.")
B["scott"] = br("<i>Scott v. Illinois</i>", P("270–271"),
 "440 U.S. 367 (1979), U.S. Supreme Court. Opinion by Justice Rehnquist. Justices Brennan, Marshall, Stevens and Blackmun dissented.",
 "Scott was convicted without counsel of shoplifting, punishable by up to a year in jail, and was fined $50.",
 "The Illinois Supreme Court affirmed.",
 "Must a state appoint counsel in a misdemeanor case where imprisonment is authorized but not imposed?",
 "Scott: the right should depend on the authorized penalty. Illinois: only actual imprisonment requires counsel (<i>Argersinger</i>).",
 "The Sixth and Fourteenth Amendments require only that no indigent be sentenced to imprisonment unless the state has given him the right to appointed counsel. Actual imprisonment, not authorized imprisonment, is the line.",
 "No right to counsel.",
 "Actual imprisonment is a penalty different in kind from fines. An authorized-penalty rule would burden the states.",
 "Affirmed.", "None.",
 "Justice Brennan dissented: the right should attach whenever imprisonment is authorized. (Justice Powell, concurring, noted that the actual-imprisonment rule forces judges to decide before trial whether jail is possible.)",
 "<i>Nichols</i> (1994) and <i>Shelton</i> (2002) refine it.")
B["ross"] = br("<i>Ross v. Moffitt</i>", P("273–274"),
 "417 U.S. 600 (1974), U.S. Supreme Court. Opinion by Justice Rehnquist. Justices Douglas, Brennan and Marshall dissented.",
 "Moffitt was convicted of forgery in North Carolina. He had counsel for his first appeal as of right but was denied counsel for a discretionary appeal to the state supreme court and a certiorari petition to the U.S. Supreme Court.",
 "The Fourth Circuit held he was entitled to counsel.",
 "Must a state appoint counsel for discretionary appeals after the first appeal as of right?",
 "Moffitt: <i>Douglas</i> logic applies. State: by then the defendant has a record, a brief and an opinion.",
 "Neither due process nor equal protection requires counsel for discretionary state appeals or Supreme Court certiorari petitions.",
 "No right to counsel.",
 "The state need not duplicate the legal arsenal of a wealthy defendant, only ensure an adequate opportunity to present claims. A discretionary court decides cases based on significance, not correctness, and the defendant already has a brief and record from the first appeal.",
 "Reversed.", "None.",
 "Justice Douglas dissented: a lawyer is needed to frame issues for discretionary review.",
 "<i>Halbert</i> (2005) distinguished it for Michigan's first-tier review after a guilty plea.")
B["faretta"] = br("<i>Faretta v. California</i>", P("282–283", "; Class 13 also covered it"),
 "422 U.S. 806 (1975), U.S. Supreme Court. Opinion by Justice Stewart. Chief Justice Burger and Justices Blackmun and Rehnquist dissented.",
 "Faretta, charged with grand theft, asked to represent himself because the public defender was overloaded. After questioning him about hearsay rules and jury challenges, the judge revoked permission and appointed a public defender. He was convicted.",
 "The California Court of Appeal affirmed.",
 "Does a defendant have a constitutional right to refuse counsel and represent himself?",
 "Faretta: the Sixth Amendment gives the defense to the accused. California: there is no right to proceed without counsel.",
 "The Sixth Amendment implies a right of self-representation. A defendant who knowingly and intelligently waives counsel may conduct his own defense, even if doing so is unwise. Technical legal knowledge is not relevant to whether the waiver is knowing.",
 "Forcing counsel on Faretta violated the Sixth Amendment.",
 "The right to make a defense is personal; counsel is an assistant. The Framers and colonial practice valued self-representation. Respect for individual autonomy outweighs the likelihood that the defendant will do worse.",
 "Vacated and remanded.", "New trial.",
 "Chief Justice Burger: the Constitution protects a fair trial, not a right to bungle one. Justice Blackmun: \"one who is his own lawyer has a fool for a client.\"",
 "Limited by <i>McKaskle</i> (standby counsel), <i>Martinez</i> (no right on appeal) and <i>Edwards</i> (mentally ill defendants).")
B["strickland"] = br("<i>Strickland v. Washington</i>", P("289–295"),
 "466 U.S. 668 (1984), U.S. Supreme Court. Opinion by Justice O'Connor. Justice Marshall dissented; Justice Brennan dissented in part.",
 "Washington pleaded guilty to three capital murders against counsel's advice. At sentencing, counsel did little investigation and presented no character or psychiatric evidence, relying on the plea colloquy to show remorse. He was sentenced to death.",
 "Florida courts denied relief. The Eleventh Circuit en banc remanded under its own standard.",
 "What standard governs claims that counsel's performance violated the Sixth Amendment?",
 "Washington: counsel failed to investigate mitigation. State: counsel made reasonable strategic choices.",
 "A defendant must show (1) deficient performance, meaning representation that fell below an objective standard of reasonableness under prevailing professional norms, with strong deference to counsel's choices; and (2) prejudice, meaning a reasonable probability that, but for counsel's errors, the result would have been different. A reasonable probability is one sufficient to undermine confidence in the outcome.",
 "Washington's claim failed on both prongs.",
 "The benchmark is whether counsel's conduct so undermined the adversarial process that the trial cannot be relied on as just. Courts must avoid hindsight. Counsel's choice to rely on the plea colloquy was reasonable, and the omitted evidence would not have changed the sentence.",
 "Reversed.", "None. Washington was executed in 1984.",
 "Justice Marshall: the performance standard is too malleable, and prejudice should not be required for a fundamentally unfair process.",
 "The governing test for all ineffectiveness claims, including plea bargaining (<i>Frye</i>, <i>Lafler</i>, Unit 6). Justice O'Connor's chambers letter (p. 328) explains why Part V applied the standard to the facts.")
B["hinton"] = br("<i>Hinton v. Alabama</i>", P("297–300"),
 "571 U.S. 263 (2014), U.S. Supreme Court. Per curiam.",
 "Hinton was charged with two capital murders based on toolmark evidence linking bullets to his mother's revolver. His lawyer, believing the court would pay only $1,000 for an expert, hired the only expert he could find for that amount, whom the jury found unconvincing. In fact, state law had been amended to allow reasonable expert fees.",
 "Hinton was sentenced to death. Alabama courts denied postconviction relief.",
 "Was counsel ineffective for failing to request more funds for a qualified expert because he misunderstood the law?",
 "Hinton: counsel's mistake of law was unreasonable. State: the choice of expert was strategic.",
 "An attorney's ignorance of a point of law fundamental to the case, combined with failure to research it, is a quintessential example of unreasonable performance under <i>Strickland</i>. The choice of expert is not reviewed, but the decision not to seek funds based on a legal mistake is.",
 "Counsel's performance was deficient. The case was remanded to assess prejudice.",
 "Counsel did not make a strategic choice; he acted on a mistaken belief about the funding limit. The case turned on the toolmark evidence.",
 "Vacated and remanded.", "Remand for prejudice. Hinton was later released in 2015 after nearly 30 years on death row.", "None.",
 "Shows that <i>Strickland</i> deference protects informed strategy, not legal error.")
B["muniz"] = br("<i>Muniz v. Smith</i>", P("301–302"),
 "647 F.3d 619 (6th Cir. 2011). Opinion by Judge Siler.",
 "Muniz, on trial in Michigan for a shooting, testified in his own defense. During the prosecutor's cross-examination, a juror saw his lawyer asleep at the defense table.",
 "The state courts denied relief, and the district court denied habeas.",
 "Does a lawyer's sleeping during part of the defendant's cross-examination require presumed prejudice under <i>Cronic</i>?",
 "Muniz: a sleeping lawyer is no lawyer at a critical stage. State: the lapse was brief, and <i>Strickland</i> applies.",
 "Prejudice is presumed under <i>Cronic</i> only if counsel slept through a substantial portion of the trial. A brief lapse is judged under <i>Strickland</i>, which requires actual prejudice.",
 "No presumed prejudice, and no showing of actual prejudice.",
 "The record did not show how long counsel slept. Other circuits require sleep during a substantial portion of trial (<i>Javor</i>, <i>Burdine</i>). Under habeas deference, the state court's decision was reasonable.",
 "Affirmed.", "None.", "None noted.",
 "Shows the line between <i>Cronic</i> (presumed prejudice) and <i>Strickland</i>.")
B["garza"] = br("<i>Garza v. Idaho</i> (Thomas, J., dissenting)", P("303–304"),
 "586 U.S. 232 (2019), U.S. Supreme Court. Majority by Justice Sotomayor. Justice Thomas, joined by Justice Gorsuch, dissented; the packet excerpts the dissent.",
 "Garza signed plea agreements that waived his right to appeal. He told his lawyer he wanted to appeal, but the lawyer did not file a notice of appeal, citing the waiver.",
 "The Idaho courts denied relief.",
 "Is prejudice presumed when counsel fails to file a requested appeal, even though the defendant signed an appeal waiver?",
 "Garza: the lawyer forfeited the appeal entirely. Idaho: the waiver meant there was nothing to lose.",
 "Majority: yes. Prejudice is presumed under <i>Roe v. Flores-Ortega</i> regardless of the waiver, because appeal waivers do not bar all claims. Dissent: the Sixth Amendment, as originally understood, guaranteed only the right to hire counsel, not appointed counsel or effective assistance.",
 "The majority found ineffective assistance.",
 "Justice Thomas's dissent: the Court's ineffective-assistance precedents rest on a dubious foundation. The original meaning of the Assistance of Counsel Clause was a right to retain counsel, and expansions such as <i>Gideon</i> and <i>Strickland</i> rest on policy, not text or history.",
 "Reversed and remanded.", "Appeal reinstated.", "See the dissent described above.",
 "The dissent signals interest in revisiting the foundations of the right to appointed and effective counsel.")
B["hurrell-harring"] = br("<i>Hurrell-Harring v. State of New York</i>", P("305–307", "; Class 13 also covered it"),
 "15 N.Y.3d 8 (2010), N.Y. Court of Appeals. Opinion by Chief Judge Lippman. Judge Pigott dissented.",
 "Indigent defendants in five New York counties brought a class action alleging that the county-funded system of indigent defense was so underfunded that they were denied counsel at arraignment and other critical stages, were jailed on unaffordable bail without lawyers, and had lawyers who did not communicate or investigate.",
 "The Appellate Division dismissed the complaint as nonjusticiable.",
 "May indigent defendants bring a civil suit claiming systemic, constructive denial of their right to counsel, rather than case-by-case <i>Strickland</i> claims?",
 "Plaintiffs: the state is failing to meet <i>Gideon</i>. State: ineffectiveness can be raised only after conviction under <i>Strickland</i>.",
 "Claims that the state has failed to provide counsel at critical stages, or that representation is so lacking as to be nominal, state a claim for constructive denial of counsel that is justiciable before conviction. <i>Strickland</i> does not govern such systemic claims.",
 "The complaint was reinstated.",
 "<i>Gideon</i>'s guarantee does not depend on guilt or innocence, and the absence of counsel at critical stages, such as arraignment and the period before trial, causes injury even to people who are not convicted.",
 "Modified and remitted.", "The case proceeded and settled in 2014, with the state taking on funding obligations for the five counties.",
 "Judge Pigott dissented: the claims belong in individual criminal cases.",
 "Class 13: <i>Gideon</i>'s promise remained unfulfilled in practice, even in New York in 2010.")
B["mccoy"] = br("<i>McCoy v. Louisiana</i>", P("311–313", "; the packet also includes oral argument, p. 334"),
 "584 U.S. 414 (2018), U.S. Supreme Court. Opinion by Justice Ginsburg. Justice Alito (joined by Thomas and Gorsuch) dissented.",
 "McCoy was charged with murdering three family members of his estranged wife and faced death. He insisted he was innocent. His lawyer, believing the evidence overwhelming, told the jury McCoy was the killer in hopes of avoiding a death sentence, over McCoy's vehement objection.",
 "McCoy was convicted and sentenced to death. The Louisiana Supreme Court affirmed.",
 "May defense counsel concede guilt over the defendant's express objection?",
 "McCoy: whether to admit guilt is his decision. Louisiana: conceding guilt was a reasonable strategy to save his life.",
 "The Sixth Amendment guarantees a defendant the right to choose the objective of his defense and to insist that counsel refrain from admitting guilt, even when counsel thinks conceding guilt offers the best chance of avoiding death.",
 "McCoy's autonomy right was violated.",
 "Some decisions are reserved for the client: whether to plead guilty, waive a jury, testify and appeal. Maintaining innocence is like these. The error is structural, so no prejudice need be shown.",
 "Reversed and remanded.", "New trial.",
 "Justice Alito dissented: the case is rare, and the lawyer conceded only one element, not guilt of first-degree murder.",
 "Contrast <i>Florida v. Nixon</i> (2004), where the defendant did not object. See the chart of fundamental and strategic decisions, p. 333.")

ITEMS = {
"courts": [
 C("betts", "Betts v. Brady|Betts", "<i>Betts v. Brady</i>", "U.S. · 1942", "States must appoint counsel for felony defendants only when special circumstances make a trial without counsel unfair.", "Packet pp. 263–265 · Class 12", L1),
 C("gideon", "Gideon v. Wainwright|Gideon", "<i>Gideon v. Wainwright</i>", "U.S. · 1963", "States must appoint counsel for indigent felony defendants. <i>Betts</i> is overruled.", "Packet pp. 266–267 · Class 12", L1),
 C("douglas", "Douglas v. California|Douglas", "<i>Douglas v. California</i>", "U.S. · 1963", "Indigents get appointed counsel on their first appeal as of right.", "Packet pp. 268–269", L2),
 C("scott", "Scott v. Illinois|Scott", "<i>Scott v. Illinois</i>", "U.S. · 1979", "A misdemeanor defendant is entitled to counsel only if actually sentenced to imprisonment.", "Packet pp. 270–271 · Class 13", L1),
 C("ross", "Ross v. Moffitt|Ross", "<i>Ross v. Moffitt</i>", "U.S. · 1974", "No right to appointed counsel for discretionary appeals or certiorari petitions.", "Packet pp. 273–274", L2),
 C("faretta", "Faretta v. California|Faretta", "<i>Faretta v. California</i>", "U.S. · 1975", "A defendant who knowingly waives counsel has a right to represent himself.", "Packet pp. 282–283 · Class 13", L3),
 C("strickland", "Strickland v. Washington|Strickland", "<i>Strickland v. Washington</i>", "U.S. · 1984", "Ineffective assistance requires deficient performance and a reasonable probability of a different result.", "Packet pp. 289–295", L4),
 C("hinton", "Hinton v. Alabama|Hinton", "<i>Hinton v. Alabama</i>", "U.S. · 2014", "Failing to seek expert funds because of a mistake about the law is deficient performance.", "Packet pp. 297–300", L4),
 C("muniz", "Muniz v. Smith|Muniz", "<i>Muniz v. Smith</i>", "6th Cir. · 2011", "A lawyer's brief sleep during cross-examination does not trigger presumed prejudice.", "Packet pp. 301–302", L4),
 C("garza", "Garza v. Idaho|Garza", "<i>Garza v. Idaho</i> (Thomas, J., dissenting)", "U.S. · 2019", "The majority presumed prejudice when counsel ignored a request to appeal despite a waiver. The dissent questions the original basis for appointed and effective counsel.", "Packet pp. 303–304", L4),
 C("hurrell-harring", "Hurrell-Harring v. State of New York|Hurrell-Harring v. New York|Hurrell-Harring", "<i>Hurrell-Harring v. State of New York</i>", "N.Y. · 2010", "Indigent defendants may sue before conviction for systemic, constructive denial of counsel.", "Packet pp. 305–307 · Class 13", L4),
 C("mccoy", "McCoy v. Louisiana|McCoy v. Illinois|McCoy", "<i>McCoy v. Louisiana</i>", "U.S. · 2018", "Counsel may not concede guilt over the defendant's express objection.", "Packet pp. 311–313, 334", L5),
],
"books": [
 N("rule-44", "Rule 44", "Federal Rule of Criminal Procedure 44(a)–(b)", "Federal rule", "Federal defendants who cannot afford counsel are entitled to appointed counsel at every stage, from the initial appearance through appeal.", "Supplement", L1, """
<dl class="brief-list">
<div><dt>Rule 44(a)</dt><dd>A defendant who is unable to obtain counsel is entitled to have counsel appointed to represent him at every stage of the proceeding from initial appearance through appeal, unless he waives this right.</dd></div>
<div><dt>Rule 44(b)</dt><dd>Federal district courts appoint counsel under the Criminal Justice Act (18 U.S.C. § 3006A).</dd></div>
<div><dt>Contrast</dt><dd>Federal law goes beyond the constitutional minimum of <i>Scott</i>, which requires counsel only when imprisonment is imposed.</dd></div>
</dl>"""),
 N("benchbook-pro-se", "Benchbook", "Benchbook § 1.02: Assignment of counsel or pro se representation", "Federal Judicial Center", "The script federal judges use to question a defendant who wants to represent himself.", "Packet pp. 326–327 · Class 13", L3, """
<dl class="brief-list">
<div><dt>Content</dt><dd>The judge asks whether the defendant has ever studied law or represented himself, and about his understanding of the charges and penalties, and knowledge of the rules of evidence and procedure. The judge warns that self-representation is unwise and that the defendant will get no special treatment, then asks whether the decision is voluntary.</dd></div>
<div><dt>Connection</dt><dd>Implements <i>Faretta</i>'s requirement that a waiver of counsel be knowing and intelligent.</dd></div>
</dl>"""),
 N("decision-chart", "Fundamental/Personal", "Fundamental versus strategic decisions (chart)", "Professor's chart", "Which decisions belong to the defendant and which to counsel.", "Packet p. 333 · Class 13", L5, """
<dl class="brief-list">
<div><dt>Defendant decides (fundamental or personal)</dt><dd>Whether to plead guilty (<i>Brookhart</i>); waive a jury; set the objective of the defense (<i>McCoy</i>); testify; and appeal.</dd></div>
<div><dt>Counsel decides (strategic)</dt><dd>Cross-examination (<i>Nixon</i>); hearsay objections; opening statements; consenting to a magistrate judge for voir dire (<i>Gonzalez</i>); testimony in the grand jury; peremptory challenges; and lesser-included-offense instructions (see <i>People v. Colville</i>, problem D1: the decision belongs to counsel).</dd></div>
</dl>"""),
],
"commentary": [
 N("nichols-shelton", "Nichols v. United States|Alabama v. Shelton|Nichols|Shelton", "A Note on <i>Nichols</i> and <i>Shelton</i>", "U.S. · 1994, 2002", "A valid uncounseled misdemeanor conviction may enhance a later sentence, but a suspended jail sentence requires counsel.", "Packet p. 272 · Class 13", L1, """
<dl class="brief-list">
<div><dt><i>Nichols v. United States</i> (1994)</dt><dd>An uncounseled DWI conviction that resulted only in a fine was valid under <i>Scott</i>, so it could be used to increase a later federal sentence, even one involving imprisonment.</dd></div>
<div><dt><i>Alabama v. Shelton</i> (2002)</dt><dd>A suspended jail sentence may not be imposed without counsel, because violating probation would lead to imprisonment for the original uncounseled conviction. Probation imposed directly, without a suspended sentence, is different.</dd></div>
<div><dt>Class 13</dt><dd>The key in <i>Nichols</i> is that the earlier conviction was valid when entered. Using it later does not create a right to counsel retroactively.</dd></div>
</dl>"""),
 N("halbert-note", "Halbert v. Michigan|Halbert", "A Note on <i>Halbert v. Michigan</i>", "U.S. · 2005", "A state must appoint counsel for the first-tier review available to a defendant who pleaded guilty, even if that review is discretionary.", "Packet p. 275", L2, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>Michigan's first-tier review of a plea-based conviction was nominally discretionary, but the court of appeals looked at the merits, and pro se defendants were often poorly educated. <i>Douglas</i>, not <i>Ross</i>, controlled, so counsel was required.</dd></div>
<div><dt>Dissent</dt><dd>Justice Thomas (joined by Scalia, Rehnquist in part): the review was discretionary, so <i>Ross</i> should govern.</dd></div>
</dl>"""),
 N("gagnon-note", "Gagnon v. Scarpelli|Gagnon", "A Note on <i>Gagnon v. Scarpelli</i>", "U.S. · 1973", "Counsel at probation revocation hearings is required case by case, when fundamental fairness demands it.", "Packet pp. 276–278", L2, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>There is no automatic right to counsel at probation or parole revocation hearings. Counsel should be provided when the probationer makes a colorable claim that he did not commit the violation, or that substantial reasons justify or mitigate it and are complex or hard to develop, and the probationer appears unable to speak effectively for himself.</dd></div>
<div><dt>Reasoning</dt><dd>Revocation hearings are informal and flexible. Automatic counsel would change their character and add costs.</dd></div>
</dl>"""),
 N("ake-note", "Ake v. Oklahoma|Ake", "A Note on <i>Ake v. Oklahoma</i>", "U.S. · 1985", "An indigent defendant whose sanity is a significant factor at trial is entitled to a psychiatrist's help.", "Packet p. 279", L2, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>When an indigent defendant makes a preliminary showing that his sanity at the time of the offense is likely to be a significant factor at trial, due process requires the state to provide access to a competent psychiatrist to examine him and help prepare the defense.</dd></div>
<div><dt>Significance</dt><dd>Extends the logic of appointed counsel to the basic tools of a defense. Compare <i>Hinton</i> (funds for experts).</dd></div>
</dl>"""),
 N("fuller-note", "Fuller v. Oregon|Fuller", "A Note on <i>Fuller v. Oregon</i>", "U.S. · 1974", "A state may require convicted defendants who later become able to pay to reimburse the cost of appointed counsel.", "Packet p. 280", L2, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>Oregon's recoupment statute was upheld. It applied only to convicted defendants who were or would be able to repay without hardship, and nonpayment due to indigence could not lead to contempt.</dd></div>
<div><dt>Reasoning</dt><dd>The statute did not chill the right to counsel, because a defendant who knows he may have to pay later if able is in the same position as someone who must pay now.</dd></div>
</dl>"""),
 N("post-faretta", "McKaskle v. Wiggins|Martinez v. Court of Appeal|Indiana v. Edwards|McKaskle|Edwards", "Notes on Post-<i>Faretta</i> Cases", "U.S. · 1984–2008", "Standby counsel is allowed, there is no right to self-representation on appeal, and states may require counsel for defendants too mentally ill to conduct a trial.", "Packet pp. 284–287, 329–330", L3, """
<dl class="brief-list">
<div><dt><i>McKaskle v. Wiggins</i> (1984)</dt><dd>A court may appoint standby counsel over the defendant's objection. Standby counsel may participate so long as the defendant keeps actual control over the case the jury sees and the jury's perception that he represents himself is preserved.</dd></div>
<div><dt><i>Martinez v. Court of Appeal</i> (2000)</dt><dd>No constitutional right to self-representation on direct appeal.</dd></div>
<div><dt><i>Indiana v. Edwards</i> (2008)</dt><dd>States may insist on counsel for defendants who are competent to stand trial but suffer from severe mental illness to the point that they cannot conduct trial proceedings themselves. The packet's appendix (p. 329) reproduces Edwards's incoherent filing. Justice Scalia, joined by Thomas, dissented.</dd></div>
<div><dt>Commentary (p. 330)</dt><dd>An article on the procedural and doctrinal problems that self-representation creates for courts.</dd></div>
</dl>"""),
 N("cronic-sullivan", "United States v. Cronic|Cuyler v. Sullivan|Cronic|Chronic", "A Note on <i>Cronic</i> and <i>Sullivan</i>", "U.S. · 1984, 1980", "Prejudice is presumed when counsel is denied or entirely fails to test the prosecution's case, and presumed in part when counsel has an actual conflict of interest.", "Packet p. 296", L4, """
<dl class="brief-list">
<div><dt><i>United States v. Cronic</i> (1984)</dt><dd>Prejudice is presumed in narrow circumstances: complete denial of counsel at a critical stage; counsel's entire failure to subject the prosecution's case to meaningful adversarial testing; and circumstances in which no lawyer could provide effective help. A young real-estate lawyer given 25 days to prepare a complex fraud case did not meet this standard.</dd></div>
<div><dt><i>Cuyler v. Sullivan</i> (1980)</dt><dd>A defendant whose lawyer actively represented conflicting interests, and whose performance was adversely affected, need not show <i>Strickland</i> prejudice.</dd></div>
<div><dt>Application</dt><dd><i>Muniz</i>: a sleeping lawyer triggers <i>Cronic</i> only if he slept through a substantial portion of trial.</dd></div>
</dl>"""),
 N("gonzalez-note", "Gonzalez v. United States|Gonzalez", "A Note on <i>Gonzalez v. United States</i>", "U.S. · 2008", "Counsel alone may consent to a magistrate judge presiding over jury selection.", "Packet pp. 309–310", L5, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>Consent to have a magistrate judge preside over voir dire in a felony trial may be given by counsel. It is a tactical decision, not one of the fundamental choices reserved to the defendant.</dd></div>
<div><dt>Concurrence</dt><dd>Justice Scalia (p. 310): the \"fundamental right\" formula has been repeated in dicta but never decided a case; what matters is whether counsel acted with the defendant's apparent authority.</dd></div>
</dl>"""),
 N("geders-perry", "Geders v. United States|Perry v. Leeke|Villarreal v. Texas|Geders|Perry|Villarreal", "A Note on <i>Geders</i>, <i>Perry</i> and <i>Villarreal</i>", "U.S. · 1976, 1989, 2026", "A judge may not bar all consultation during an overnight recess, may bar it during a short break, and may bar discussion of ongoing testimony overnight.", "Packet p. 314", L6, """
<dl class="brief-list">
<div><dt><i>Geders v. United States</i> (1976)</dt><dd>An order barring the defendant from talking with his lawyer during an overnight recess between direct and cross-examination violated the right to counsel.</dd></div>
<div><dt><i>Perry v. Leeke</i> (1989)</dt><dd>A court may bar consultation during a short recess (15 minutes) while the defendant is testifying, because a testifying defendant has no constitutional right to consult his lawyer while his testimony is under way.</dd></div>
<div><dt><i>Villarreal v. Texas</i> (2026)</dt><dd>During an overnight recess in the middle of the defendant's testimony, the judge let him consult his lawyer about the trial (such as a new plea offer or calling another witness) but not about his ongoing testimony. The Court upheld the order: what is forbidden is consultation about the testimony itself, not incidental discussion of testimony while addressing protected topics. The note observes that the line will be hard to police; the Court admitted it "may not always be razor sharp."</dd></div>
</dl>"""),
 N("gideon-papers", "Gideon: An Epitaph|Gideon's Trumpet", "Gideon's petition, conference notes and Anthony Lewis's epitaph", "Primary sources", "Justice Murphy's and Douglas's conference notes in <i>Betts</i> and <i>Gideon</i>, Gideon's handwritten petition, and Anthony Lewis's 1972 tribute.", "Packet pp. 315–324 · Class 12", L1, """
<dl class="brief-list">
<div><dt>Conference notes (pp. 315–316)</dt><dd>In <i>Betts</i>, the Justices debated incorporation, with Black for total incorporation. In <i>Gideon</i>, Chief Justice Warren said there is no constitutional difference between capital and other felony cases.</dd></div>
<div><dt>Gideon's petition (pp. 317–319)</dt><dd>Written on prison stationery, it asserts that \"the United States Supreme Court says I am entitled to be represented by counsel.\"</dd></div>
<div><dt>Lewis, \"Gideon: An Epitaph\" (pp. 320–324)</dt><dd>On Gideon's death: at his retrial with a lawyer he was acquitted, and the case changed the lives of thousands of defendants.</dd></div>
</dl>"""),
 N("counsel-data", "BJS Special Report|Misdemeanor approaches", "Counsel data and approaches to misdemeanor counsel", "Charts and BJS report", "Possible rules for counsel in misdemeanor cases, a chart of right-to-counsel cases, and Bureau of Justice Statistics data on who is represented.", "Packet pp. 325, 331–332 · Class 13", L1, """
<dl class="brief-list">
<div><dt>Misdemeanor approaches (p. 325)</dt><dd>Six possible rules: (1) counsel in all criminal prosecutions; (2) counsel whenever imprisonment is authorized (Brennan's dissent in <i>Scott</i>); (3) counsel for all serious misdemeanors (over six months), and for petty ones only in special circumstances (Powell's concurrence in <i>Argersinger</i>); (4) counsel for all serious misdemeanors, and for petty ones only when jail is actually imposed (Blackmun's dissent in <i>Scott</i>); (5) counsel only when jail is actually imposed (<i>Scott</i>); (6) counsel for all serious misdemeanors, matching the jury right (Florida's position in <i>Argersinger</i>).</dd></div>
<div><dt>Case chart (p. 331)</dt><dd>From <i>Powell</i> and <i>Johnson v. Zerbst</i> (1938, federal felonies) through <i>Betts</i>, <i>Griffin</i>, <i>Hamilton</i>, <i>Gideon</i>, <i>Douglas</i>, <i>Ross</i>, <i>Scott</i>, <i>Nichols</i> and <i>Shelton</i>.</dd></div>
<div><dt>BJS report (p. 332)</dt><dd>Nearly all felony defendants in federal and large state courts had counsel, hired or appointed, but a significant share of federal misdemeanor defendants represented themselves.</dd></div>
</dl>"""),
 N("oconnor-letter", "", "Justice O'Connor's chambers letter on <i>Strickland</i>", "Mar. 13, 1984", "O'Connor explains why the draft opinion applied the new standard to the facts in Part V.", "Packet p. 328", L4, """
<dl class="brief-list">
<div><dt>Content</dt><dd>Responding to a colleague, Justice O'Connor wrote that Part V of the draft applied the standards to the facts because doing so was both possible and helpful, giving lower courts a concrete illustration of how the test works.</dd></div>
</dl>"""),
],
"lectures": [
 N("class-11", "", "Class 11: Guest speaker (public defender)", "Oct 14, 2026", "The chief public defender of a rural West Texas office on the realities of indigent defense.", "Class notes 261014", L4, """
<h4>Key points</h4>
<ul>
<li>The speaker heads a regional office founded in 2017 covering seven rural counties with a small staff of lawyers, social workers and investigators.</li>
<li>He described defense work as emotionally intense and the defender's role as challenging local power structures.</li>
<li>He compared horizontal representation (different lawyers handle different stages) with vertical representation (one lawyer per case), favoring a client-centered model over either.</li>
</ul>"""),
 N("class-12", "", "Class 12: The right to appointed counsel", "Oct 19, 2026", "From English practice through <i>Powell</i>, <i>Johnson v. Zerbst</i> and <i>Betts</i> to <i>Gideon</i>.", "Class notes 261019", L1, """
<h4>Key points</h4>
<ul>
<li>Eighteenth-century England allowed retained counsel in misdemeanors but not felonies, an anomaly Blackstone criticized.</li>
<li><i>Powell</i>: broad rhetoric, narrow holding. <i>Johnson v. Zerbst</i> (1938): counsel in all federal felonies.</li>
<li><i>Betts</i>: special-circumstances test. Black's dissent argued for total incorporation. The test was applied unevenly before <i>Gideon</i>.</li>
<li><i>Gideon</i>: overruled <i>Betts</i>. Twenty-two states filed in support of Gideon; only two other states supported Florida (packet p. 267).</li>
</ul>"""),
 N("class-13", "", "Class 13: Limits of appointed counsel; self-representation", "Oct 21, 2026", "<i>Scott</i>, <i>Nichols</i>, <i>Shelton</i>, <i>Hurrell-Harring</i> and <i>Faretta</i>.", "Class notes 261021", L3, """
<h4>Key points</h4>
<ul>
<li>Actual imprisonment triggers the misdemeanor right (<i>Scott</i>). A valid uncounseled conviction may enhance later sentences (<i>Nichols</i>). A suspended sentence needs counsel (<i>Shelton</i>).</li>
<li>New York provides broader statutory counsel rights. <i>Hurrell-Harring</i>: in 2010, ten of twenty plaintiffs allegedly had no counsel at arraignment.</li>
<li><i>Faretta</i>: the right to self-representation, and its tension with the right to counsel.</li>
</ul>"""),
],
"problems": [
 N("u3-problems", "", "Right to counsel problems", "4 parts", "Uncounseled misdemeanors, limiting pro se cross-examination of a victim, ineffectiveness in pleas and severance, and who decides on lesser-included charges, concessions and witnesses.", "Packet pp. 335–336", L4, """
<dl class="brief-list">
<div><dt>A. Appointed counsel</dt><dd>An uncounseled misdemeanor with probation and a curfew: can it enhance a later felony? Can a violation lead to jail? Is there a right to counsel at the violation hearing? Does a suspended sentence change the answers?</dd></div>
<div><dt>B. Self-representation</dt><dd>A pro se kidnapping defendant is barred from personally cross-examining his terrified former girlfriend; standby counsel asks his questions (<i>Partin v. Kentucky</i>).</dd></div>
<div><dt>C. Effective assistance</dt><dd>Failing to warn that proffer statements could be used if the deal collapsed (<i>Davis v. Greiner</i>); failing to seek severance of molestation and pornography counts (<i>State v. Sutherby</i>); wrong advice about consecutive sentences where the prosecutor would never have offered less (<i>People v. Bank</i>).</dd></div>
<div><dt>D. Decision-making</dt><dd>A defendant refuses a lesser-included charge against counsel's advice (<i>People v. Colville</i>); counsel concedes the shooting over the defendant's objection (<i>McCoy</i>); a client forbids calling his ailing father, the key witness.</dd></div>
</dl>"""),
],
}

SYN_ADD = [
 ("u3-l4", "Hinton v. Alabama", "Muniz v. Smith", "6th Cir. 2011", "limits", "A lawyer who sleeps briefly during the defendant's cross-examination does not trigger presumed prejudice; the defendant must show actual prejudice.", "<i>Cronic</i> applies only to a substantial absence of counsel."),
]

OVERVIEW = """
<p class="ov-lede">The right to counsel is the right that makes the others usable. This unit traces when the state must pay for a lawyer, when a defendant may refuse one, what counts as a lawyer so bad that the conviction cannot stand, and which decisions belong to the client rather than the lawyer.</p>
<div class="ov-grid">
  <section>
    <h4>What the unit covers</h4>
    <ul>
      <li><b>Appointed counsel.</b> From the special-circumstances test of <i>Betts</i> to <i>Gideon</i>'s rule for all felonies; for misdemeanors, only actual imprisonment triggers the right (<i>Scott</i>, <i>Nichols</i>, <i>Shelton</i>).</li>
      <li><b>Beyond trial.</b> Counsel on the first appeal of right (<i>Douglas</i>, <i>Halbert</i>) but not discretionary review (<i>Ross</i>); case by case at revocation hearings (<i>Gagnon</i>); expert help when sanity is at issue (<i>Ake</i>); recoupment of fees (<i>Fuller</i>).</li>
      <li><b>Self-representation.</b> A knowing waiver lets the defendant proceed alone (<i>Faretta</i>), subject to standby counsel, no right on appeal, and limits for severe mental illness.</li>
      <li><b>Effective assistance.</b> <i>Strickland</i>'s two prongs, presumed prejudice under <i>Cronic</i> and <i>Sullivan</i>, and systemic challenges (<i>Hurrell-Harring</i>).</li>
      <li><b>Client control.</b> The defendant decides whether to plead, waive a jury, testify, appeal and maintain innocence (<i>McCoy</i>); counsel decides tactics (<i>Gonzalez</i>).</li>
    </ul>
  </section>
  <section>
    <h4>Questions to be ready for</h4>
    <ul>
      <li>Was imprisonment actually imposed, or a suspended sentence that could become imprisonment?</li>
      <li>Is the proceeding a first appeal of right, or discretionary review?</li>
      <li>Was the lawyer's error a strategic choice or a mistake of law? Can the defendant show a reasonable probability of a different outcome?</li>
      <li>Is the decision fundamental (the client's) or strategic (the lawyer's)?</li>
      <li>Policy: is <i>Gideon</i>'s promise met in practice, and what remedies work?</li>
    </ul>
  </section>
</div>
<p class="ov-lines"><span class="ov-label">Synthesis</span><a class="goto" href="#u3-l1">Counsel at trial</a><a class="goto" href="#u3-l2">Appeals and other proceedings</a><a class="goto" href="#u3-l3">Self-representation</a><a class="goto" href="#u3-l4">Ineffective assistance</a><a class="goto" href="#u3-l5">Client control</a><a class="goto" href="#u3-l6">Consulting during trial</a></p>
"""

# Basis notes corrected by the provenance review (Dec 2026)
B['garza']["basis"] = "The dissent fields are written from the packet (Unit 3 pp. 303–304), which excerpts only Part III of Justice Thomas's dissent. The facts, procedural history and majority holding are from general knowledge."
