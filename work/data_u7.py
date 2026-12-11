L1, L2, L3, L4, L5, L6 = [f"u7-l{i}" for i in range(1, 7)]
def P(pages, extra=""): return f"Written from the packet text (Unit 7 pp. {pages}){extra}."
def br(name, basis, *f): return dict(name=name, basis=basis, f=list(f))
def C(k, g, t, m, s, src, line, l="", briefs=None): return dict(k=k, g=g, l=l, t=t, m=m, s=s, src=src, line=line, briefs=briefs or [k])
def N(k, g, t, m, s, src, line, html, l=""): return dict(k=k, g=g, l=l, t=t, m=m, s=s, src=src, line=line, html=html)

B = {}
B["somerville"] = br("<i>Illinois v. Somerville</i>", P("188–190", "; Class 23 also covered it"),
 "410 U.S. 458 (1973), U.S. Supreme Court. Opinion by Justice Rehnquist. Justice White (joined by Douglas and Brennan) and Justice Marshall dissented.",
 "Somerville was indicted in Illinois for theft. The day after the jury was sworn, before any evidence, the prosecutor realized the indictment did not allege intent to permanently deprive the owner of his property, a necessary element. Under Illinois law the defect was \"jurisdictional\": it could not be cured by amendment or waived, and any conviction could be set aside on appeal or in a later proceeding. The judge granted the state's motion for a mistrial. The next day (November 3) the grand jury returned a proper indictment.",
 "Somerville's double jeopardy objection was overruled, and he was retried and convicted. The Illinois courts affirmed. On federal habeas, the Seventh Circuit held that retrial violated the Double Jeopardy Clause.",
 "When a judge declares a mistrial over the defendant's objection because the indictment is fatally defective, does the Double Jeopardy Clause bar retrial on a valid indictment?",
 "Somerville: jeopardy had attached, the mistrial cost him his right to a verdict from the first jury, and the defect was the state's own error (as in <i>Downum</i>). State: continuing would have been pointless, since any conviction would be reversed.",
 "Once jeopardy attaches, a mistrial declared over the defendant's objection permits retrial only if there was \"manifest necessity\" for it, or the \"ends of public justice\" would otherwise be defeated (the standard of <i>United States v. Perez</i>, 1824). A judge properly declares a mistrial if an impartial verdict cannot be reached, or if a conviction could be reached but would certainly be reversed on appeal because of an obvious procedural error.",
 "The mistrial met the manifest-necessity standard, so retrial was allowed.",
 "If an error would make reversal on appeal a certainty, it would not serve the ends of public justice to make the state continue a trial whose result it could not keep. The mistrial was the only way under Illinois law to correct the defect, the delay was minimal, and the procedure could not be manipulated to the defendant's prejudice. That distinguishes <i>Downum v. United States</i> (1963), where the mistrial for a missing prosecution witness worked as a continuance that let the prosecution strengthen its case.",
 "Reversed.", "None. The conviction stood.",
 "Justice White dissented: the mistrial came from the state's own error, and Somerville lost his chance to be acquitted by the first jury, as in <i>Downum</i> and <i>United States v. Jorn</i> (1971). Justice Marshall dissented: the judge could have continued the trial, which would not have been useless to a defendant who might be acquitted; assuming conviction is inevitable is inconsistent with the presumption of innocence. He also argued that a prophylactic rule, like <i>Downum</i>, should apply to misdrawn indictments.",
 "Class 23 contrasted <i>Downum</i> (no manifest necessity, because the mistrial let the prosecution fix an evidentiary gap) with <i>Somerville</i> (manifest necessity, because it fixed a legal defect). Problem A3 turns on the timing of the error's discovery.")
B["washington"] = br("<i>Arizona v. Washington</i>", P("191–193", "; Class 23 also covered it"),
 "434 U.S. 497 (1978), U.S. Supreme Court. Opinion by Justice Stevens. Justice Blackmun concurred in the result. Justice White dissented; Justice Marshall, joined by Justice Brennan, dissented.",
 "Washington's 1971 murder conviction was set aside because the prosecutor had withheld exculpatory evidence. At his second trial, defense counsel told the jury in his opening statement that the evidence had been \"hidden\" by the prosecutor and that the Arizona Supreme Court had ordered a new trial because of that misconduct. The judge, after argument over two days, granted the prosecutor's motion for a mistrial. He did not expressly find \"manifest necessity\" or say he had considered alternatives.",
 "The Arizona Supreme Court refused review. On federal habeas, the district court held that the Double Jeopardy Clause barred retrial, and the Ninth Circuit affirmed.",
 "Was there \"manifest necessity\" for a mistrial declared over the defendant's objection because of defense counsel's improper opening statement, and must the trial judge expressly find it?",
 "Washington: curative instructions would have cured any prejudice, and the judge made no finding of necessity. State: the remarks were irrelevant and incurably prejudicial.",
 "The prosecutor bears a heavy burden of showing a \"high degree\" of necessity for a mistrial declared over the defendant's objection. The degree of appellate scrutiny depends on the reason. The strictest scrutiny applies when the mistrial is based on the unavailability of prosecution evidence or when the prosecutor may be seeking a tactical advantage. Great deference applies to a mistrial for a genuinely deadlocked jury, and also to a mistrial based on the judge's assessment of possible juror bias. The mistrial stands unless the judge acted \"irrationally or irresponsibly.\" No explicit finding of manifest necessity is required if the record supports it.",
 "Retrial was allowed.",
 "The judge saw and heard the jurors and the argument and is best placed to assess whether the improper remarks affected their impartiality. Some judges might have given a cautionary instruction instead, and in a strict sense the mistrial was not \"necessary,\" but this judge acted deliberately: he heard both sides at length and showed concern for the double jeopardy consequences.",
 "Reversed.", "None.",
 "Justice Marshall, joined by Justice Brennan, dissented: where the need for a mistrial is not obvious, the record must show that the judge considered alternatives or found incurable prejudice. This record did neither.",
 "Class 23: the existence of reasonable alternatives to a mistrial does not by itself bar retrial; the professor said manifest necessity sounds strict but is not applied strictly. Problem A5 (multiple defendants).")
B["allen"] = br("<i>Allen v. United States</i>", P("194", "; Class 23 discussed the Allen charge"),
 "164 U.S. 492 (1896), U.S. Supreme Court. Opinion by Justice Brown.",
 "The packet excerpt does not state the facts of the crime. After the main charge, the jury returned to the courtroom, apparently for further instructions, and the judge gave a lengthy supplemental charge: absolute certainty cannot be expected; the verdict must be each juror's own, not mere acquiescence; but jurors should examine the question with candor and deference to one another and listen \"with a disposition to be convinced.\" If most jurors favored conviction, a dissenting juror should consider whether his doubt was reasonable when it made no impression on so many equally honest and intelligent jurors; if most favored acquittal, the minority should ask whether their own judgment was correct.",
 "Allen was convicted in federal court and sought review in the Supreme Court, assigning error to the supplemental instructions among other rulings.",
 "May a judge instruct a jury that has not reached a verdict to keep deliberating and to reconsider their views in light of the majority's?",
 "Allen: the instruction pressured jurors in the minority to give up their views. The packet excerpt does not state the government's argument.",
 "A judge may encourage a deadlocked jury to continue deliberating, telling jurors that the verdict must be each juror's own conviction, but that they should listen to one another with a disposition to be convinced, and that a dissenting juror should consider whether his doubt is reasonable when it makes no impression on the others.",
 "The supplemental instruction was proper.",
 "The instructions were taken from charges approved by the highest courts of Massachusetts (<i>Commonwealth v. Tuey</i>) and Connecticut. The verdict must represent each juror's opinion, but opinions may change through discussion: \"the very object of the jury system is to secure unanimity by a comparison of views.\" A juror should not go into the jury room with a blind determination to hold his opinion or close his ears to the arguments of equally honest and intelligent jurors.",
 "Affirmed.", "None.", "None noted in the packet excerpt.",
 "Such an instruction is called an \"<i>Allen</i> charge\" or \"dynamite charge.\" Class 23: courts should encourage verdicts but not coerce them, and the packet reprints the Third Circuit's milder deadlock instruction (p. 234). A hung jury is the classic case of manifest necessity for a mistrial.")
B["kennedy"] = br("<i>Oregon v. Kennedy</i>", P("195–197", "; Class 23 also covered it"),
 "456 U.S. 667 (1982), U.S. Supreme Court. Opinion by Justice Rehnquist. Justice Brennan (joined by Marshall) concurred in the judgment. Justice Powell concurred (omitted). Justice Stevens, joined by Justices Brennan, Marshall and Blackmun, concurred in the judgment.",
 "Kennedy was tried for theft of an oriental rug. After the trial court sustained objections to the prosecutor's questions about why the state's expert witness had filed a criminal complaint against Kennedy, the prosecutor asked the witness whether he had never done business with Kennedy \"because he is a crook.\" The court granted Kennedy's motion for a mistrial.",
 "After a hearing at which the prosecutor testified, the trial court found that the prosecutor did not intend to cause a mistrial, and Kennedy was retried and convicted. The Oregon Court of Appeals held retrial barred because the prosecutor's conduct amounted to \"overreaching.\"",
 "When a defendant successfully moves for a mistrial because of prosecutorial misconduct, when does the Double Jeopardy Clause bar a retrial?",
 "Kennedy: the misconduct was serious overreaching that forced him to abandon the trial. State: by moving for the mistrial he gave up his right to a verdict from the first jury.",
 "When the defendant moves for or consents to a mistrial, the manifest-necessity standard does not apply, and retrial is generally allowed. The only exception is where the prosecutor's conduct giving rise to the motion was intended to provoke (\"goad\") the defendant into moving for a mistrial.",
 "Retrial was not barred, because the trial court found the prosecutor did not intend to provoke a mistrial.",
 "Since the defendant chose to end the trial, his right to complete it before the first jury is not the same concern. A broader \"overreaching\" or harassment standard offers no guidance, because every rational prosecutor tries to \"prejudice\" the defendant with evidence of guilt. An intent standard is manageable: it calls only for a finding of fact, inferred from objective facts and circumstances.",
 "Reversed and remanded.", "On remand, the Oregon Supreme Court applied a broader state-constitution standard but still allowed retrial (see the Note on State Law).",
 "Justice Brennan, joined by Justice Marshall, noted that Oregon remained free to give broader protection under its own constitution. Justice Stevens, joined by three others, concurred in the judgment but objected that the Court had needlessly narrowed the exception: it should also cover egregious misconduct that renders the defendant's choice to continue or abort meaningless, such as harassment or deliberately injecting just enough prejudice to win, though only in a \"rare and compelling case.\"",
 "Class 23: the question is why, not whether, the prosecutor acted improperly, and subjective intent is very hard to prove, as in <i>Armstrong</i>, <i>Youngblood</i> and <i>Lovasco</i>. Class 26 listed <i>Kennedy</i> as an example of an intent-based test for a sample essay question. Problems A5–A6.")
B["fong-foo"] = br("<i>Fong Foo v. United States</i>", P("199–201", "; Class 23 also covered it"),
 "369 U.S. 141 (1962), U.S. Supreme Court. Per curiam. Justice Harlan concurred; Justice Clark dissented.",
 "A corporation and two of its employees were tried before a jury for conspiracy and for concealing material facts from a federal agency (18 U.S.C. §§ 371, 1001), in what promised to be a long and complicated trial over defective weather devices supplied to the government. After seven days, with three government witnesses heard and a fourth testifying, the judge directed the jury to acquit all defendants, apparently because of supposed misconduct by the Assistant U.S. Attorney, a supposed lack of credibility in the prosecution witnesses, or both. A formal judgment of acquittal was entered.",
 "The court of appeals granted the government's petition for mandamus, set aside the acquittal and ordered a new trial.",
 "May an acquittal be set aside and the defendant retried when the acquittal rested on an egregiously erroneous foundation?",
 "Defendants: an acquittal is final. Government: the judge had no power to direct an acquittal on these grounds.",
 "A verdict of acquittal is final and cannot be reviewed without putting the defendant twice in jeopardy, even if it is based on an \"egregiously erroneous foundation.\"",
 "The acquittal barred retrial.",
 "The trial was held under a valid indictment in a court with jurisdiction, and it ended with a final judgment of acquittal. The court of appeals thought, \"not without reason,\" that the acquittal rested on an egregiously erroneous foundation, but under <i>United States v. Ball</i> (1896) a verdict of acquittal is final and cannot be reviewed without putting the defendant twice in jeopardy.",
 "Reversed.", "None. The acquittal stood.", "Justice Harlan concurred: if the acquittal had rested solely on prosecutorial misconduct, he thought retrial would not be barred, but he could not attribute it to that alone. Justice Clark dissented: a judge who has not heard the government's case has no power to direct an acquittal, and such a judgment is a nullity; \"acquittal\" is \"no magic open sesame.\" If there was misconduct, the remedy was a mistrial and discipline of the prosecutor, not punishing the public. Justice Whittaker did not participate.",
 "Class 23: an erroneous acquittal is still an acquittal. Applied in problem B1, where the judge improperly weighed a witness's credibility on a motion for judgment of acquittal. Confirmed in <i>McElrath</i> (2024).")
B["us-v-scott"] = br("<i>United States v. Scott</i>", P("204–206"),
 "437 U.S. 82 (1978), U.S. Supreme Court. Opinion by Justice Rehnquist. Justice Brennan, joined by Justices White, Marshall and Stevens, dissented.",
 "Scott, a police officer, was indicted for distributing narcotics. Before trial and again during it, he moved to dismiss two counts because of prejudicial pre-indictment delay. At the close of the evidence the district court granted the motion on those two counts. The jury acquitted him on a third count.",
 "The government appealed the dismissal of the two counts. The Sixth Circuit held the appeal barred by the Double Jeopardy Clause, following <i>United States v. Jenkins</i> (1975).",
 "May the government appeal a mid-trial dismissal, granted on the defendant's own motion, that does not rest on guilt or innocence?",
 "Scott: jeopardy had attached and the trial ended in his favor, so an appeal leading to retrial is barred. Government: the dismissal was not an acquittal; Scott chose to end the trial on grounds unrelated to guilt.",
 "When a defendant, after jeopardy attaches, successfully seeks to end the trial on a basis unrelated to factual guilt or innocence, the government may appeal and, if it wins, retry him. An \"acquittal\" occurs only when the ruling, whatever its label, actually resolves in the defendant's favor some or all of the factual elements of the offense. A judgment based on an essentially factual defense, such as insanity or entrapment, also counts as an acquittal.",
 "The government's appeal was not barred. <i>Jenkins</i> was overruled.",
 "Two principles are settled: a conviction reversed on appeal on any ground other than insufficient evidence may be retried (<i>Ball</i>, <i>Burks</i>), and an acquittal, by jury verdict or by a ruling that the evidence is insufficient, ends the prosecution. The law gives acquittals special weight because a second trial after acquittal risks the government wearing down an innocent defendant. A judge's label does not control; what matters is whether the ruling resolved the factual elements. A dismissal for pre-indictment delay is a legal judgment that a defendant, though culpable, may not be punished because of a constitutional violation. Having chosen to seek termination on that ground, Scott suffered no injury the Clause protects against.",
 "Reversed and remanded.", "The government's appeal of the dismissal of count one could proceed; the packet does not state the outcome.",
 "Justice Brennan, joined by three Justices, dissented: the Clause protects the defendant from a second trial however his first trial ends, and the distinction between acquittals and other terminations favorable to the defendant is unworkable.",
 "<i>Smith v. United States</i> (2023) relied on <i>Scott</i>'s distinction between rulings about factual guilt and rulings on other grounds. Problem B3 (a judgment of acquittal based on a mistaken view of the elements).")
B["smith-2023-dj"] = br("<i>Smith v. United States</i> (2023)", P("210–216", "; Class 23 applied it to problem B2. The same case appears in Unit 2 on venue"),
 "599 U.S. 236 (2023), U.S. Supreme Court. Opinion by Justice Alito, unanimous.",
 "Timothy Smith, a software engineer and angler in Mobile, Alabama, used a web application to take the coordinates of private artificial fishing reefs from the website of StrikeLines, a company that sells such coordinates. He then offered to stop publicizing the data in exchange for more coordinates. He was indicted in the Northern District of Florida for theft of trade secrets, although he acted from Mobile (Southern District of Alabama) and the servers were in Orlando (Middle District of Florida).",
 "The district court left venue to the jury, which convicted, and denied Smith's motion for a judgment of acquittal under Rule 29. The Eleventh Circuit held that venue was improper but that the remedy was vacating the conviction, not acquittal, and that retrial in a proper venue would not violate double jeopardy.",
 "Does the Constitution bar retrial when a conviction is reversed because the trial took place in the wrong venue, before a jury drawn from the wrong district?",
 "Smith: the Venue and Vicinage Clauses are \"inseparably interwoven\" with the Double Jeopardy Clause; because a jury can acquit for lack of venue, a judicial ruling that venue was improper should have the same effect. Government: the usual remedy for trial error is retrial.",
 "Except as the Double Jeopardy Clause prohibits, a defendant whose conviction is reversed may be retried. The Clause bars retrial only when a trial ends with a resolution of the defendant's culpability, that is, of some or all of the factual elements of the offense or an essentially factual defense. A reversal for improper venue or vicinage, even if labeled a \"judgment of acquittal\" under Rule 29, does not resolve culpability, so retrial in a proper venue is permitted.",
 "The Venue and Vicinage Clauses do not bar retrial, and the Double Jeopardy Clause is not triggered.",
 "Remedies should fit the injury, and the remedy for trial error in almost all cases is a new trial. A judicial decision on venue is fundamentally different from a jury's general verdict of acquittal, which courts may not question because the jury's grounds cannot be known. \"Culpability is the touchstone\" (<i>Evans v. Michigan</i>). Like a dismissal for pre-indictment delay in <i>Scott</i>, a venue ruling is consistent with the defendant's guilt.",
 "Affirmed.", "Smith could be retried in a proper district.",
 "None.",
 "Class 23 (problem B2): venue is not an element and is proved only by a preponderance, so a venue ruling is not a genuine acquittal. But a general jury verdict of \"not guilty\" on a venue dispute would probably bar retrial, because no one can tell whether the jury acquitted on venue or on the elements. Class 26: the government can \"move the case across the bridge\" and retry it.")
B["missouri-hunter"] = br("<i>Missouri v. Hunter</i>", P("218–220"),
 "459 U.S. 359 (1983), U.S. Supreme Court. Opinion by Chief Justice Burger. Justice Marshall, joined by Justice Stevens, dissented.",
 "Hunter and two accomplices robbed a Kansas City supermarket. Hunter forced the manager at gunpoint to open the safes, struck him with his revolver, and fired at a police officer as the robbers fled. He was convicted in one trial of first-degree robbery, armed criminal action and assault with malice. Missouri's armed criminal action statute punishes any felony committed with a dangerous or deadly weapon and states that its punishment is \"in addition to\" the punishment for the underlying felony. He received concurrent terms of 10 years for robbery and 15 years for armed criminal action, plus 5 consecutive years for assault.",
 "The Missouri Court of Appeals, bound by Missouri Supreme Court precedent, reversed the armed criminal action conviction as double jeopardy.",
 "Does the Double Jeopardy Clause bar cumulative punishment, in a single trial, under two statutes that define the \"same offense\" under the <i>Blockburger</i> test, when the legislature has specifically authorized cumulative punishment?",
 "Hunter: robbery in the first degree is included in armed criminal action, so punishing both is double punishment for the same offense. State: the legislature expressly authorized both punishments.",
 "With respect to cumulative sentences imposed in a single trial, the Double Jeopardy Clause does no more than prevent the sentencing court from prescribing greater punishment than the legislature intended. The <i>Blockburger</i> test (whether each offense requires proof of a fact the other does not) is a rule of statutory construction that creates a presumption against multiple punishment; it does not control where the legislature clearly intends cumulative punishment.",
 "Hunter could be punished for both armed criminal action and first-degree robbery in one trial.",
 "Because Hunter faced only one trial, the issue was only multiple punishment. In <i>Whalen</i> (1980) and <i>Albernaz</i> (1981) the Court treated <i>Blockburger</i> as a rule of statutory construction that presumes a legislature does not intend to punish the same offense twice, absent a clear indication otherwise. The Missouri Supreme Court had construed the two statutes as defining the same crime but also recognized that the legislature intended cumulative punishment. That construction binds the Court, but the federal constitutional conclusion does not. \"Legislatures, not courts, prescribe the scope of punishments.\"",
 "Vacated and remanded.", "None stated in the packet excerpt.",
 "Justice Marshall, joined by Justice Stevens, dissented: the Clause limits the legislature as well as courts and prosecutors, and two convictions for the same offense carry consequences beyond the sentence.",
 "Followed in <i>Barrett v. United States</i> (2026), where Congress had not clearly authorized two convictions.")
B["harris-oklahoma"] = br("<i>Harris v. Oklahoma</i>", P("223"),
 "433 U.S. 682 (1977), U.S. Supreme Court. Per curiam. Justice Brennan, joined by Justice Marshall, concurred.",
 "A companion of Harris shot and killed a grocery clerk in Tulsa during a robbery the two committed. Harris was convicted of felony murder; under Oklahoma law, proof of the underlying felony (robbery with firearms) was needed to prove felony murder. He was then tried and convicted separately for the robbery with firearms.",
 "His motion to dismiss on double jeopardy grounds was denied, and the Oklahoma Court of Criminal Appeals affirmed.",
 "After a conviction for felony murder, may the state prosecute the defendant separately for the underlying felony?",
 "Harris: he had already been convicted of the robbery as part of the felony murder. State: it conceded that all the ingredients of the robbery had to be proved in the murder case.",
 "When conviction of a greater crime cannot be had without conviction of a lesser crime, the Double Jeopardy Clause bars prosecution for the lesser crime after conviction of the greater one.",
 "The robbery prosecution violated the Double Jeopardy Clause.",
 "A person tried and convicted for a crime that includes various incidents cannot be tried a second time for one of those incidents (<i>In re Nielsen</i>, 1889; cf. <i>Brown v. Ohio</i>, 1977). The underlying felony is a lesser included offense of felony murder.",
 "Reversed.", "The robbery conviction was vacated.",
 "Justice Brennan, joined by Justice Marshall, concurred: the Clause should require the state to prosecute in one proceeding all charges arising from a single criminal act or transaction (the \"same transaction\" test).",
 "A packet note adds that under <i>United States v. Dixon</i> (1993), the order of the two prosecutions does not matter. Problem D1(d).")
B["ashe"] = br("<i>Ashe v. Swenson</i>", P("224–226"),
 "397 U.S. 436 (1970), U.S. Supreme Court. Opinion by Justice Stewart. Justices Black and Harlan concurred (omitted). Justice Brennan, joined by Justices Douglas and Marshall, concurred. Chief Justice Burger dissented.",
 "Three or four masked men robbed six poker players in a basement in Missouri. Ashe was charged with seven offenses, including six separate robberies. At his first trial, for robbing a player named Knight, the proof that a robbery occurred was unassailable, but the evidence that Ashe was one of the robbers was weak. The jury found him \"not guilty due to insufficient evidence.\" Six weeks later he was tried for robbing another player, Roberts. With stronger identification testimony, he was convicted.",
 "The Missouri Supreme Court affirmed. Federal habeas was denied, and the Eighth Circuit affirmed.",
 "Does the Double Jeopardy Clause bar a second prosecution that depends on a factual issue the first jury necessarily decided in the defendant's favor?",
 "Ashe: the first jury decided he was not one of the robbers. State: robbing Roberts was a different offense from robbing Knight.",
 "Collateral estoppel (issue preclusion) is part of the Double Jeopardy Clause: when an issue of ultimate fact has once been determined by a valid and final judgment, it cannot be litigated again between the same parties. Where the earlier acquittal was a general verdict, the court must examine the whole record and ask whether a rational jury could have based its verdict on an issue other than the one the defendant seeks to foreclose.",
 "The second prosecution was barred.",
 "The only rationally conceivable issue at the first trial was whether Ashe was one of the robbers, and the jury found he was not. The state conceded that it treated the first trial as a \"dry run\" and refined its presentation for the second. The Clause protects an acquitted person from having to \"run the gantlet\" a second time.",
 "Reversed and remanded.", "The conviction was set aside.",
 "Justice Brennan, joined by Justices Douglas and Marshall, concurred: the Clause should require joinder of all charges from a single criminal act, occurrence, episode or transaction, with narrow exceptions. Chief Justice Burger dissented: collateral estoppel is a civil doctrine with no basis in the Clause, and the first jury might have acquitted on another ground.",
 "Applied in <i>Harris v. Washington</i> (1971); questioned by the plurality in <i>Currier v. Virginia</i> (2018). Problem E1.")
B["harris-washington"] = br("<i>Harris v. Washington</i>", P("227–228"),
 "404 U.S. 55 (1971), U.S. Supreme Court. Per curiam. Justices Douglas, Brennan and Marshall would also have reversed on Justice Brennan's same-transaction view. Chief Justice Burger and Justice Blackmun dissented.",
 "A bomb mailed to Ralph Burdick's home exploded, killing Burdick and Harris's infant son and seriously injuring Harris's estranged wife. Harris was tried for Burdick's murder and acquitted. He was immediately rearrested and charged with murdering his son and assaulting his wife.",
 "The Washington Court of Appeals barred the second prosecution under collateral estoppel. The Washington Supreme Court reversed: a threatening letter had been excluded at the first trial on grounds unrelated to its reliability, and would be admissible at the second, so the issue of identity had not been \"fully litigated.\"",
 "Does collateral estoppel bar a second prosecution when the state will have evidence that was excluded at the first trial?",
 "Harris: the first jury decided he did not mail the bomb. State: identity was not fully litigated, because key evidence was excluded.",
 "Once an issue of ultimate fact has been decided in the defendant's favor, collateral estoppel under the Double Jeopardy Clause applies regardless of whether the first jury considered all relevant evidence and regardless of the state's good faith in bringing the second prosecution.",
 "The second prosecution was barred.",
 "The state conceded that the first jury decided the ultimate issue of identity. <i>Ashe v. Swenson</i> squarely controls.",
 "Reversed.", "None.",
 "Chief Justice Burger dissented, adhering to his <i>Ashe</i> dissent and noting the second trial would rest on different evidence. Justice Blackmun dissented: he rejected both <i>Ashe</i>'s constitutional collateral estoppel and the same-transaction theory, which would protect multiple separate murders.",
 "Shows that the state cannot avoid collateral estoppel by pointing to evidence it lacked at the first trial.")
B["currier"] = br("<i>Currier v. Virginia</i> (plurality excerpt)", P("229–230", ". Facts and the majority holding come from general knowledge, since the packet excerpts only the plurality's Part III"),
 "585 U.S. 493, 138 S. Ct. 2144 (2018), U.S. Supreme Court. Opinion by Justice Gorsuch; Part III, excerpted in the packet, was joined only by Chief Justice Roberts and Justices Thomas and Alito. Justice Ginsburg dissented (referred to in the excerpt).",
 "The packet excerpt does not state the facts. From general knowledge of the case: Currier was charged in Virginia with burglary, grand larceny and unlawful possession of a firearm by a felon. Because evidence of his prior convictions could prejudice the jury on the other charges, he agreed to sever the gun charge and try it separately. Acquitted of burglary and larceny at the first trial, he argued that the Double Jeopardy Clause barred the second trial on the gun charge, or at least relitigation of issues the first jury had decided. The excerpt notes that the parties \"agreed to hold a second trial covering much the same terrain.\"",
 "From general knowledge of the case: he was convicted at the second trial, and the Virginia courts affirmed.",
 "Does the Double Jeopardy Clause bar relitigating issues or evidence, as civil issue preclusion would, when the defendant agreed to separate trials?",
 "Currier: civil issue-preclusion principles, carried into the Clause by <i>Ashe</i>, barred relitigating issues the first jury decided. The plurality's response follows.",
 "Plurality: <i>Ashe</i>'s test is demanding. It forbids a second trial only if, to convict, the prosecution must prevail on an issue the first jury necessarily resolved in the defendant's favor, meaning it would have been irrational for the jury to acquit without so finding. The Clause bars retrial of the same offense, measured by its statutory elements (<i>Blockburger</i>), not the relitigation of issues or evidence.",
 "The plurality concluded that the Clause did not bar the second trial or the relitigation of issues. (From general knowledge: a majority held that because Currier consented to the separate trials, he could not claim a double jeopardy violation, and his conviction was affirmed.)",
 "The text of the Clause speaks of offenses, not issues; only the Seventh Amendment's Reexamination Clause, for civil cases, resembles issue preclusion. At common law the pleas of former acquittal and conviction barred only a second prosecution for the same act and crime. The Court has refused to adopt a \"same transaction\" test. Civil preclusion would not even help many defendants, since it usually does not apply when the losing party (here the government, which cannot appeal an acquittal) could not obtain review. States and Congress may adopt broader preclusion rules if they wish.",
 "Affirmed.", "None.",
 "The excerpt mentions Justice Ginsburg's dissent, which raised concern about the growing number of criminal offenses.",
 "Signals that four Justices would confine <i>Ashe</i> narrowly. Class 23 noted that successive prosecutions would not be tested.")

ITEMS = {
"courts": [
 C("somerville", "Illinois v. Somerville", "<i>Illinois v. Somerville</i>", "U.S. · 1973", "A mistrial over the defendant's objection to cure a fatally defective indictment met the \"manifest necessity\" standard, so retrial was allowed.", "Packet pp. 188–190 · Class 23", L1, l="Somerville"),
 C("washington", "Arizona v. Washington", "<i>Arizona v. Washington</i>", "U.S. · 1978", "A judge's mistrial for possible juror bias after defense counsel's improper opening gets great deference, even without an express finding of necessity.", "Packet pp. 191–193 · Class 23", L1, l="Washington"),
 C("allen", "Allen v. United States|Allen charge", "<i>Allen v. United States</i>", "U.S. · 1896", "A judge may urge a deadlocked jury to keep deliberating and to reconsider their views in light of the others'.", "Packet p. 194 · Class 23", L1, l="Allen"),
 C("kennedy", "Oregon v. Kennedy", "<i>Oregon v. Kennedy</i>", "U.S. · 1982", "After a mistrial the defendant requested, retrial is barred only if the prosecutor intended to goad the defendant into moving for it.", "Packet pp. 195–197 · Classes 23, 26", L1, l="Kennedy"),
 C("fong-foo", "Fong Foo v. United States|Fong Foo", "<i>Fong Foo v. United States</i>", "U.S. · 1962", "An acquittal bars retrial even if it rests on an egregiously erroneous foundation.", "Packet pp. 199–201 · Class 23", L2),
 C("us-v-scott", "United States v. Scott", "<i>United States v. Scott</i>", "U.S. · 1978", "The government may appeal a mid-trial dismissal the defendant sought on grounds unrelated to factual guilt, such as pre-indictment delay.", "Packet pp. 204–206", L2, l="Scott"),
 C("smith-2023-dj", "Smith v. United States (2023)", "<i>Smith v. United States</i> (2023)", "U.S. · 2023", "A conviction reversed for trial in the wrong venue may be retried in a proper one, because a venue ruling does not resolve culpability.", "Packet pp. 210–216 · Classes 23, 26", L3, l="Smith v. United States|Smith"),
 C("missouri-hunter", "Missouri v. Hunter", "<i>Missouri v. Hunter</i>", "U.S. · 1983", "In a single trial, cumulative punishment for the \"same offense\" is allowed if the legislature clearly authorized it.", "Packet pp. 218–220", L4, l="Hunter"),
 C("harris-oklahoma", "Harris v. Oklahoma", "<i>Harris v. Oklahoma</i>", "U.S. · 1977", "After a conviction for felony murder, the state may not separately prosecute the underlying felony.", "Packet p. 223", L5),
 C("ashe", "Ashe v. Swenson|Ashe", "<i>Ashe v. Swenson</i>", "U.S. · 1970", "Collateral estoppel is part of double jeopardy: an issue of ultimate fact decided by an acquittal cannot be relitigated.", "Packet pp. 224–226", L5),
 C("harris-washington", "Harris v. Washington", "<i>Harris v. Washington</i>", "U.S. · 1971", "Collateral estoppel applies even if the state has new evidence that was excluded at the first trial.", "Packet pp. 227–228", L5),
 C("currier", "Currier v. Virginia|Currier", "<i>Currier v. Virginia</i> (Gorsuch, J., plurality excerpt)", "U.S. · 2018", "Four Justices read <i>Ashe</i> narrowly: the Clause bars retrial of the same offense, not relitigation of issues or evidence.", "Packet pp. 229–230", L5),
],
"books": [
 N("third-circuit-deadlock", "Third Circuit deadlock instruction", "Third Circuit model deadlock instruction", "Model jury instruction", "A milder modern version of the <i>Allen</i> charge: keep deliberating and re-examine your views, but do not surrender honest convictions just to reach a verdict.", "Packet pp. 234–235 · Class 23", L1, """
<dl class="brief-list">
<div><dt>Content (p. 234)</dt><dd>The judge tells a deadlocked jury that difficulty is not unusual, that jurors have a duty to consult with a view to agreement if they can do so \"without violence to individual judgment,\" that they should not hesitate to change an opinion they become convinced is wrong, but should not surrender an honest conviction solely because of others' views or to return a verdict. The instruction stresses there is no hurry.</dd></div>
<div><dt>Comment (p. 235)</dt><dd>Cites state cases on mistrials when a juror is lost and the prosecution refuses to proceed with 11: <i>People v. Loving</i> (mistrial appropriate), <i>Hutchens v. District Court</i> (mistrial inappropriate where the state refused without a cogent reason) and <i>State v. Gorwell</i> (retrial barred only if the refusal showed a deliberate intent to gain a better chance to convict). Compare problem A1.</dd></div>
<div><dt>Class 23</dt><dd>Courts should encourage verdicts but not coerce them. A \"strong\" <i>Allen</i> charge pushes harder toward a verdict than a \"weak\" one like this.</dd></div>
</dl>"""),
 N("usc-3731", "18 U.S.C. § 3731|§ 3731|Criminal Appeals Act", "18 U.S.C. § 3731 (appeal by the United States)", "Federal statute", "The government may appeal dismissals, new-trial orders, pretrial suppression orders and release orders, except where the Double Jeopardy Clause bars further prosecution.", "Packet p. 236 · Class 23", L2, """
<dl class="brief-list">
<div><dt>Dismissals and new trials</dt><dd>The United States may appeal an order dismissing an indictment or information, or granting a new trial, as to any count, \"except that no appeal shall lie where the double jeopardy clause ... prohibits further prosecution.\"</dd></div>
<div><dt>Suppression orders</dt><dd>It may appeal an order suppressing evidence or requiring return of seized property, if made before jeopardy attaches and before verdict, and if the U.S. Attorney certifies that the appeal is not for delay and the evidence is substantial proof of a material fact.</dd></div>
<div><dt>Release orders</dt><dd>It may appeal orders granting release or denying revocation of release.</dd></div>
<div><dt>Timing and construction</dt><dd>Appeals must be filed within 30 days and are to be \"liberally construed.\"</dd></div>
<div><dt>Class 23</dt><dd>The key question is whether a government win on appeal would require another trial after an acquittal. If so, there is no appeal. <i>Scott</i> notes that the 1971 version of the statute shifted the debate from statutory construction to the meaning of the Clause.</dd></div>
</dl>"""),
],
"commentary": [
 N("crist-note", "Crist v. Bretz|Crist", "A Note on <i>Crist v. Bretz</i>", "U.S. · 1978", "Jeopardy attaches in a jury trial when the jury is impaneled and sworn, and in a bench trial when the first witness is sworn.", "Packet p. 187 · Class 23", L1, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>The federal rule that jeopardy \"attaches\" (the point from which the Double Jeopardy Clause protects the defendant) when the jury is impaneled and sworn is part of the constitutional guarantee and applies to the states.</dd></div>
<div><dt>Reasoning</dt><dd>Justice Stewart: the defendant's \"valued right to have his trial completed before a particular tribunal\" is an essential part of the guarantee, together with the finality of judgments and protection from the ordeal of repeated trials. The moment of attachment is \"the linchpin for all double jeopardy jurisprudence.\"</dd></div>
<div><dt>Class 23</dt><dd>If jeopardy has not attached, there is no double jeopardy issue (problem A4: charges dismissed after the jury was selected but before it was sworn).</dd></div>
</dl>"""),
 N("kennedy-state-note", "State v. Kennedy", "A Note on State Law (<i>State v. Kennedy</i> on remand)", "Or. · 1983", "Oregon's constitution bars retrial when an official knowingly engages in incurably prejudicial misconduct and intends or is indifferent to a mistrial, but Kennedy still lost.", "Packet p. 197 · Class 23", L1, """
<dl class="brief-list">
<div><dt>Oregon standard</dt><dd>Retrial is barred when improper official conduct is so prejudicial that only a mistrial can cure it, if the official knows the conduct is improper and prejudicial and either intends or is indifferent to the resulting mistrial.</dd></div>
<div><dt>Application</dt><dd>There was no conscious misconduct: no persistence after objections were sustained and no prior warnings. Kennedy's claim was denied.</dd></div>
<div><dt>Other states</dt><dd>The note reports that seven states have adopted standards broader than the federal one.</dd></div>
</dl>"""),
 N("mcelrath-note", "McElrath v. Georgia|McElrath", "A Note on <i>McElrath</i>", "U.S. · 2024", "An acquittal is an acquittal, even if it seems inconsistent with a guilty verdict on another count.", "Packet p. 202", L2, """
<dl class="brief-list">
<div><dt>Facts</dt><dd>For one homicide, the jury found McElrath \"not guilty by reason of insanity\" of malice murder and \"guilty but mentally ill\" of felony murder. The Georgia Supreme Court found the verdicts \"repugnant\" (grossly inconsistent), set both aside, and authorized a new trial on both.</dd></div>
<div><dt>Holding</dt><dd>Unanimously, \"an acquittal is an acquittal\" despite its apparent inconsistency with other verdicts, and it bars a new prosecution for the same offense. Holding otherwise \"would impermissibly authorize judges to usurp the jury's role.\" Georgia may address the vacated felony murder conviction under state law.</dd></div>
<div><dt>Concurrence</dt><dd>Justice Alito: the Court expressed no view on whether an inconsistent not-guilty verdict that the trial judge does not accept is an acquittal.</dd></div>
</dl>"""),
 N("wilson-note", "United States v. Wilson", "A Note on <i>United States v. Wilson</i>", "U.S. · 1975", "The government may appeal a judge's post-verdict acquittal, because winning would only reinstate the jury's guilty verdict.", "Packet p. 203 · Classes 23, 25", L2, """
<dl class="brief-list">
<div><dt>Holding</dt><dd>Justice Marshall: when a judge enters an acquittal after the jury returned a guilty verdict, the government may appeal. Reversal would \"merely reinstate the jury's verdict\" without a second trial.</dd></div>
<div><dt>Reasoning</dt><dd>\"A defendant has no legitimate claim to benefit from an error of law when that error could be corrected without subjecting him to a second trial before a second trier of fact.\"</dd></div>
<div><dt>Dissent</dt><dd>Justice Douglas, joined by Justice Brennan.</dd></div>
<div><dt>Class 23</dt><dd>Under Rule 29(b) a judge may reserve decision on a motion for judgment of acquittal, let the jury decide, and then acquit; the government can appeal. The professor called this \"half an exception,\" because no second trial occurs. If the jury hung instead (problem B5), there is no verdict to reinstate, so no appeal.</dd></div>
</dl>""", l="Wilson"),
 N("ball-burks-lockhart", "United States v. Ball|Ball v. United States|Burks v. United States|Lockhart v. Nelson|Ball|Burks|Lockhart", "A Note on <i>Ball</i>, <i>Burks</i> and <i>Lockhart</i>", "U.S. · 1896, 1978, 1988", "A reversed conviction may be retried, unless the reversal was for insufficient evidence; sufficiency is measured by all the evidence the trial court admitted, even evidence wrongly admitted.", "Packet pp. 208–209 · Class 23", L3, """
<dl class="brief-list">
<div><dt><i>Ball v. United States</i> (1896)</dt><dd>A defendant who gets a conviction reversed for pretrial or trial error may be retried. Otherwise society would pay too high a price, and appellate courts might be less willing to reverse (<i>United States v. Tateo</i>, 1964).</dd></div>
<div><dt><i>Burks v. United States</i> (1978)</dt><dd>Exception: if the conviction is reversed because the evidence was insufficient, retrial is barred. The appellate ruling means the trial court should have entered a judgment of acquittal, and it would be arbitrary to treat an appellate acquittal differently from a trial-level one.</dd></div>
<div><dt><i>Lockhart v. Nelson</i> (1988)</dt><dd>If all the admitted evidence (A, B and C) was sufficient but some of it (A) was wrongly admitted and the rest is insufficient, retrial is allowed. The reviewing court considers all evidence the trial court admitted, just as a trial judge ruling on a motion for acquittal would. Justice Marshall, joined by Justices Brennan and Blackmun, dissented.</dd></div>
<div><dt>Class 23</dt><dd>Trial error means retrial; insufficient evidence means an appellate acquittal. Problems C1–C3.</dd></div>
</dl>"""),
 N("barrett-note", "Barrett v. United States|Barrett", "A Note on <i>Barrett v. United States</i>", "U.S. · 2026", "Congress did not authorize two convictions for one act under 18 U.S.C. § 924(c) and § 924(j), which fail the <i>Blockburger</i> test.", "Packet p. 221", L4, """
<dl class="brief-list">
<div><dt>Question</dt><dd>Section 924(c) punishes possessing a firearm in connection with a crime of violence or drug trafficking; § 924(j) punishes more harshly a § 924(c) violation that causes death. If one act violates both, may the defendant be punished consecutively for two crimes?</dd></div>
<div><dt>Holding</dt><dd>Justice Jackson: the two provisions fail the <i>Blockburger</i> test (each does not require an element the other does not), which creates a presumption that Congress did not intend separate punishment. Nothing showed Congress meant to \"disavow <i>Blockburger</i>,\" so multiple punishment was impermissible. A footnote left open whether Congress could authorize two convictions consistent with the Double Jeopardy Clause.</dd></div>
<div><dt>Concurrence</dt><dd>Justice Gorsuch: the test for multiple punishment in one proceeding and for successive prosecution is the same, <i>Blockburger</i> \"full stop\"; it is a constitutional command, not a presumption.</dd></div>
<div><dt>Source</dt><dd>Decided in 2026; this summary relies only on the packet note.</dd></div>
</dl>"""),
 N("dual-sovereignty-note", "Gamble v. United States|United States v. Lanza|Bartkus v. Illinois|Abbate v. United States|Heath v. Alabama|Gamble|Lanza|Bartkus|Heath", "A Note on the Dual Sovereignty Doctrine", "Professor's note", "The federal government and each state are separate sovereigns, so each may prosecute the same act; <i>Gamble</i> (2019) reaffirmed the doctrine.", "Packet p. 232", L6, """
<dl class="brief-list">
<div><dt><i>United States v. Lanza</i> (1922)</dt><dd>An act that is a crime under both national and state law offends both sovereigns and may be punished by both.</dd></div>
<div><dt>Applications</dt><dd><i>Bartkus v. Illinois</i> (1959): state conviction after a federal acquittal for the same act. <i>Abbate v. United States</i> (1959): federal conviction after a state conviction. <i>Heath v. Alabama</i> (1985): Alabama conviction for a hired murder after a guilty plea to the same crime in Georgia, because states are as sovereign toward each other as toward the federal government.</dd></div>
<div><dt><i>Gamble v. United States</i> (2019)</dt><dd>Despite criticism by commentators, the Court reaffirmed the doctrine.</dd></div>
</dl>"""),
 N("dj-case-chart", "", "Double jeopardy cases (chart)", "Professor's chart", "The cases organized into general principles and four categories: mistrial without consent, mistrial with consent, retrial after acquittal and retrial after reversal.", "Packet p. 233 · Class 23", L1, """
<dl class="brief-list">
<div><dt>General principles</dt><dd><i>Benton v. Maryland</i> (1969, incorporation against the states); <i>Crist v. Bretz</i> (1978, when jeopardy attaches).</dd></div>
<div><dt>Mistrial without the defendant's consent</dt><dd><i>United States v. Perez</i> (1824); <i>Downum</i> (1963); <i>Somerville</i> (1973); <i>Arizona v. Washington</i> (1978).</dd></div>
<div><dt>Mistrial with consent</dt><dd><i>Oregon v. Kennedy</i> (1982).</dd></div>
<div><dt>Retrial after acquittal</dt><dd><i>Fong Foo</i> (1962); <i>Martin Linen Supply</i> (1977); <i>Wilson</i> (1975); <i>Scott</i> (1978).</dd></div>
<div><dt>Retrial after reversal</dt><dd><i>Ball</i> (1896); <i>Burks</i> (1978); <i>Lockhart</i> (1988); <i>Smith</i> (2023).</dd></div>
</dl>"""),
 N("russian-juries", "", "Paul, \"Twelve not-so-angry Russians\"", "Magazine article", "A report on Russia's reintroduced jury trials, where judges openly helped prosecutors and the high court reversed many acquittals.", "Packet pp. 237–238", L2, """
<dl class="brief-list">
<div><dt>Content</dt><dd>At a murder trial in Ivanovo, the judge rebuked defense counsel, hinted to the prosecutor about evidence and witnesses he had forgotten, and argued with the defense in front of the jury. The article reports that jury acquittal rates rose from about half a percent in the Soviet era to about 20 percent in 1997, then fell to 15 percent, and that Russia's highest court reversed one-third of jury acquittals the previous year, often on technicalities.</dd></div>
<div><dt>Connection</dt><dd>A contrast with the American rule that the government cannot appeal an acquittal (<i>Fong Foo</i>).</dd></div>
</dl>"""),
 N("england-retrial", "", "\"Try, Try Again\": England's double jeopardy reform", "Magazine article", "England now allows the Court of Appeal to order a retrial after an acquittal if there is \"new and compelling\" evidence.", "Packet p. 239 · Class 23", L2, """
<dl class="brief-list">
<div><dt>Content</dt><dd>Billy Dunlop was declared not guilty of murder after two hung juries, and later confessed. The article traces the rule against double jeopardy to the dispute between Henry II and Thomas Becket, and reports that a new English crime law allows retrial after acquittal on \"new and compelling\" evidence.</dd></div>
<div><dt>Class 23</dt><dd>Under the American approach, even compelling new evidence of guilt does not allow retrial after a valid acquittal.</dd></div>
</dl>"""),
 N("hung-jury-rates", "", "Federal hung jury rates, 1980–1997 (chart)", "Chart", "A chart of the share of federal criminal and civil jury trials ending in a hung jury, roughly 1 to 3 percent.", "Packet p. 240", L1, """
<dl class="brief-list">
<div><dt>Content</dt><dd>The chart plots federal hung jury rates for criminal cases, civil cases and all cases from 1980 to 1997. Its vertical axis runs from 0 to 4 percent. The exact values are not legible in the packet copy.</dd></div>
<div><dt>Connection</dt><dd>A deadlocked jury is the classic case of manifest necessity for a mistrial (<i>Arizona v. Washington</i>).</dd></div>
</dl>"""),
 N("successive-prosecution-chart", "", "Successive prosecution: what is the \"same offense\" (chart)", "Professor's chart", "Applying <i>Blockburger</i>: robbery and armed robbery are the same offense, but robbery and robbery by a bank officer are not.", "Packet p. 241", L5, """
<dl class="brief-list">
<div><dt>Test</dt><dd><i>Blockburger</i>: whether each offense contains an element not contained in the other. Robbery is a lesser included offense of armed robbery.</dd></div>
<div><dt>Examples</dt><dd>(1) Convicted of robbery: cannot be reprosecuted for armed robbery. (2) Acquitted of armed robbery: cannot be reprosecuted for robbery. (3) Acquitted of armed robbery: may be prosecuted for robbery by a bank officer. (4) Convicted of armed robbery: may be prosecuted for robbery by a bank officer.</dd></div>
<div><dt>Exam scope</dt><dd>Class 23: successive prosecutions will not be tested.</dd></div>
</dl>"""),
],
"lectures": [
 N("class-23", "", "Class 23: Double jeopardy (recorded)", "Nov 27, 2026", "Four categories of double jeopardy: mistrial without consent, mistrial with consent, acquittal, and reversal of a conviction.", "Class notes 261127", L1, """
<h4>Key points</h4>
<ul>
<li>The Clause was incorporated against the states in 1969 (<i>Benton</i>, overruling <i>Palko</i>). Jeopardy attaches when the jury is sworn, or in a bench trial when the first witness is called (<i>Crist</i>). Madison proposed a one-trial rule, which the Clause as interpreted does not adopt.</li>
<li>Mistrial without consent: manifest necessity (<i>Perez</i>), balancing society's interest in a fair determination against the defendant's interest in not \"running the gauntlet twice.\" <i>Downum</i> (no necessity; the mistrial let the prosecution fix missing witnesses) versus <i>Somerville</i> (necessity; it fixed a legal defect). <i>Arizona v. Washington</i>: deference unless the judge acted irrationally or irresponsibly. The professor: manifest necessity is more a label for the conclusion than a test, and retrial is usually allowed.</li>
<li>Mistrial with consent: prosecutorial goading (<i>Kennedy</i>), which turns on the prosecutor's subjective intent and is very hard to prove. With multiple defendants, analyze each separately (problem A5). Rule 26.3 requires the court to let each party comment, consent or object, and suggest alternatives before declaring a mistrial, creating a record.</li>
<li>Acquittal: acquittals are \"magic\" and final (<i>Martin Linen</i>, <i>Fong Foo</i>), protecting the jury's independence. A Rule 29(a) judgment of acquittal asks whether a reasonable juror could convict, not whether the judge would; it cannot be appealed. Under Rule 29(b) the judge may reserve decision and acquit after a guilty verdict, which the government can appeal (<i>Wilson</i>). A venue ruling is not an acquittal (<i>Smith</i>).</li>
<li>Reversal: trial error allows retrial (<i>Ball</i>); insufficient evidence is an appellate acquittal (<i>Burks</i>).</li>
<li>Exam scope: successive prosecutions will not be tested.</li>
</ul>"""),
 N("class-26-u7", "", "Class 26: Review session (double jeopardy points)", "Dec 7, 2026", "Expect one or two questions on the double jeopardy video; <i>Kennedy</i> as an intent-based test; venue dismissals do not bar retrial.", "Class notes 261207", L1, """
<h4>Key points</h4>
<ul>
<li>Know the material in the double jeopardy video; expect about one or two questions on it, and not the uncovered portion.</li>
<li>Sample essay on intent-based tests: <i>Oregon v. Kennedy</i> (goading) alongside <i>Armstrong</i>, <i>Batson</i> and <i>Youngblood</i>.</li>
<li>If venue is not established the case is dismissed, but double jeopardy does not bar retrial in the right district (<i>Smith</i>): the government can \"move the case across the bridge.\"</li>
<li>A double jeopardy claim can be raised and appealed before trial, usually on an expedited basis (<i>Abney</i>, Unit 8).</li>
</ul>"""),
],
"problems": [
 N("u7-problems", "", "Double jeopardy problems", "5 parts", "Aborted proceedings, reprosecution after acquittal, retrial after reversal, successive prosecutions and collateral estoppel.", "Packet pp. 242–245 · Class 23", L1, """
<dl class="brief-list">
<div><dt>A. Aborted proceedings</dt><dd>(1) The prosecution refuses an 11-person jury after a juror falls ill. (2) The defendant's collapsed lung and a mistrial rather than a continuance (<i>Dunkerley v. Hogan</i>). (3) A sheriff paces off 92 feet for deliberating jurors; the judge declares a mistrial just as the jury reports a not-guilty verdict (<i>Cory v. District Court</i>; Class 23: retrial barred, since the error came late and letting the jury return its verdict was an alternative). (4) Drug charges dismissed before the jury was sworn, then reindicted (<i>Palmer</i>; Class 23: jeopardy had not attached). (5) A faulty interpreter; two defendants seek a mistrial and two oppose it (<i>Huang</i>). (6) A reversal for knowingly false testimony, claimed to have been used to avoid an acquittal.</dd></div>
<div><dt>B. Reprosecution after acquittal</dt><dd>(1) A judge improperly weighs credibility on a motion for judgment on the evidence (<i>State v. McKissack</i>). (2) Judgment for the defendant for failure to prove venue. (3) Acquittal on a mistaken view that receiving a fee is an element, versus dismissal for failure to allege it. (4) A new trial for publicity, then a judgment of acquittal. (5) A reserved Rule 29 motion granted after a hung jury.</dd></div>
<div><dt>C. Reversal of a conviction</dt><dd>Evidence wrongly admitted that made the case sufficient; evidence wrongly excluded; reversal on speedy trial grounds.</dd></div>
<div><dt>D. Successive prosecutions</dt><dd>Burglary and armed burglary; felony murder after robbery (<i>Harris v. Oklahoma</i>); robbery then grand larceny; felony murder based on rape; felon in possession after acquittal of armed robbery; a lesser included offense after reversal (<i>Anderson v. Mullin</i>); prior-acts evidence (<i>Dowling</i>); joyriding after acquittal of auto theft.</dd></div>
<div><dt>E. Collateral estoppel</dt><dd>If Ashe had been convicted at the first trial, could he be retried for robbing a second player, and multiply punished?</dd></div>
</dl>"""),
],
}

SYN_ADD = []

OVERVIEW = """
<p class="ov-lede">The Double Jeopardy Clause of the Fifth Amendment says no person shall be \"twice put in jeopardy\" for the same offense. This unit asks when a second trial is allowed: after a mistrial, after an acquittal, after a conviction is reversed, for a second charge arising from the same events, and by a different government. Class 23 organized the first part into four categories, each with its own test.</p>
<div class="ov-grid">
  <section>
    <h4>What the unit covers</h4>
    <ul>
      <li><b>When jeopardy attaches.</b> When the jury is sworn, or when the first witness is sworn in a bench trial (<i>Crist</i>). Before then, the Clause does not apply.</li>
      <li><b>Mistrials.</b> Over the defendant's objection, retrial requires \"manifest necessity\" (<i>Somerville</i>, <i>Arizona v. Washington</i>); a hung jury is the classic case (<i>Allen</i>). At the defendant's request, retrial is barred only if the prosecutor intended to goad the motion (<i>Kennedy</i>).</li>
      <li><b>Acquittals.</b> Final even if badly wrong (<i>Fong Foo</i>, <i>McElrath</i>). The government may appeal only if winning would not require a new trial (<i>Wilson</i>) or the ruling did not resolve factual guilt (<i>Scott</i>).</li>
      <li><b>Reversed convictions.</b> Retrial is allowed after trial error (<i>Ball</i>, <i>Smith</i>) but not after reversal for insufficient evidence (<i>Burks</i>, limited by <i>Lockhart</i>).</li>
      <li><b>Same offense.</b> Multiple punishment in one trial depends on legislative intent (<i>Missouri v. Hunter</i>, <i>Barrett</i>). Successive prosecutions turn on <i>Blockburger</i> (<i>Harris v. Oklahoma</i>) and collateral estoppel (<i>Ashe</i>, <i>Harris v. Washington</i>, questioned in <i>Currier</i>).</li>
      <li><b>Separate sovereigns.</b> Federal and state governments, and different states, may each prosecute the same act (the dual sovereignty doctrine, reaffirmed in <i>Gamble</i>).</li>
    </ul>
  </section>
  <section>
    <h4>Questions to be ready for</h4>
    <ul>
      <li>Had jeopardy attached? Did the defendant consent to the mistrial?</li>
      <li>Without consent: were there alternatives, whose error was it, could the mistrial help the prosecution strengthen its case, and when was the error discovered?</li>
      <li>Was there a genuine acquittal, meaning a ruling on factual guilt? Would a government win on appeal require a second trial, or only reinstate a guilty verdict?</li>
      <li>Was a conviction reversed for trial error or for insufficient evidence?</li>
      <li>Exam scope (Classes 23, 24, 26): one or two true/false questions on the recorded lecture; successive prosecutions will not be tested.</li>
    </ul>
  </section>
</div>
<p class="ov-lines"><span class="ov-label">Synthesis</span><a class="goto" href="#u7-l1">Mistrials</a><a class="goto" href="#u7-l2">Acquittals</a><a class="goto" href="#u7-l3">Reversed convictions</a><a class="goto" href="#u7-l4">Multiple punishment</a><a class="goto" href="#u7-l5">Successive prosecutions</a><a class="goto" href="#u7-l6">Separate sovereigns</a></p>
"""
