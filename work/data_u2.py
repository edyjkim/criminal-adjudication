L1, L2, L3, L4, L5, L6, L7 = [f"u2-l{i}" for i in range(1, 8)]
def P(pages, extra=""): return f"Written from the packet text (Unit 2 pp. {pages}){extra}."
def br(name, basis, *f): return dict(name=name, basis=basis, f=list(f))

B = {}
B["batchelder"] = br("<i>United States v. Batchelder</i>", P("100–101", "; Class 4 also covered it"),
 "442 U.S. 114 (1979), U.S. Supreme Court. Opinion by Justice Marshall, unanimous.",
 "Batchelder, a felon with about ten prior convictions, received a firearm that had traveled in interstate commerce. Two federal statutes covered his conduct: one carried a five-year maximum, the other a two-year maximum. He was charged and sentenced under the five-year provision.",
 "Convicted at a jury trial and sentenced to five years. The Seventh Circuit held he could be sentenced only to the two-year maximum.",
 "When two statutes punish the same conduct with different penalties, may the prosecutor choose the harsher one?",
 "Batchelder: the overlap makes the law vague and lets the prosecutor, not Congress, set the penalty. Government: each statute is clear, and charging choices are prosecutorial.",
 "When an act violates more than one criminal statute, the government may prosecute under either, so long as it does not discriminate against any class of defendants. Overlapping statutes are not unconstitutionally vague when each clearly defines the conduct and penalty.",
 "Batchelder could be sentenced under the five-year statute.",
 "Each statute gave fair notice. Choosing between them is like any other charging decision, which is not an unconstitutional delegation. Selectivity is limited only by equal protection.",
 "Reversed.", "The five-year sentence was reinstated.", "None.",
 "The basic authority for charge selection. Class 4 used it to show how overlapping statutes (such as school-zone drug laws) give prosecutors leverage.")
B["attica"] = br("<i>Inmates of Attica Correctional Facility v. Rockefeller</i>", P("102–103"),
 "477 F.2d 375 (2d Cir. 1973). Opinion by Judge Mansfield.",
 "After the 1971 Attica prison uprising and its violent suppression, inmates alleged that state troopers and guards had killed and beaten prisoners, and that no one had been prosecuted for those crimes.",
 "The inmates sued to compel the U.S. Attorney to investigate and prosecute federal civil rights violations, and a state prosecutor to prosecute state crimes. The district court dismissed.",
 "Can a court order prosecutors to investigate and prosecute?",
 "Inmates: federal law says officials \"shall\" prosecute civil rights violations. Prosecutors: charging decisions belong to the executive.",
 "Federal courts will not compel a prosecutor to bring charges. The decision whether to prosecute is committed to prosecutorial discretion, even when a statute uses mandatory language.",
 "Dismissal affirmed.",
 "Courts lack manageable standards for reviewing charging decisions, which turn on evidence, resources and priorities. Judicial supervision would raise separation-of-powers problems and require courts to second-guess investigations.",
 "Affirmed.", "None.", "None.",
 "The leading case for the non-reviewability of decisions not to prosecute.")
B["pataki"] = br("<i>Johnson v. Pataki</i>", P("104–106"),
 "229 A.D.2d 242 (N.Y. App. Div. 1997), affirmed 91 N.Y.2d 214 (1997). Opinion by Justice Wallach.",
 "New York restored the death penalty in 1995. Bronx District Attorney Robert Johnson announced he did not intend to seek it. When a police officer was killed in the Bronx, Johnson would not assure the Governor that he had no policy against seeking death; he left the door only slightly ajar. Governor Pataki then issued Executive Order No. 27, directing the Attorney General to supersede Johnson in that prosecution only.",
 "Johnson challenged the Governor's order. The trial court dismissed.",
 "May the Governor supersede an elected district attorney who adopts a blanket policy of not seeking the death penalty?",
 "Johnson: the order usurped his elected office and discretion. Governor: state law authorizes him to direct the Attorney General to take over any prosecution.",
 "Under the Executive Law, the Governor may supersede a district attorney and assign the Attorney General. Such an exercise of executive authority is not open to court review unless the Governor acted without constitutional or statutory authority. A district attorney's discretion gives way to the State's interest in applying its laws uniformly.",
 "The supersession order was valid.",
 "The Governor has the constitutional duty to take care that the laws are faithfully executed. Johnson's stated policy amounted to declining to apply a statute the legislature enacted.",
 "Affirmed.", "The Attorney General prosecuted the case.", "None noted in the packet.",
 "A limit on prosecutorial discretion that comes from within the executive branch, not the courts. Class 5 listed it among the few limits on prosecutors.")
B["in-re-us"] = br("<i>In re United States</i>", P("107–108", "; Class 8 also discussed Rule 48(a)"),
 "345 F.3d 450 (7th Cir. 2003). Opinion by Judge Posner.",
 "Bitsky, a Wisconsin police officer, was indicted for violating an arrestee's civil rights and for obstruction. Under a plea agreement he would plead to one obstruction count and the government would dismiss the rest. The judge rejected the agreement as too lenient. Bitsky pleaded guilty anyway, and the government moved under Rule 48(a) to dismiss the other counts. The judge refused to dismiss the civil rights count and appointed a private lawyer to prosecute it.",
 "The government petitioned for a writ of mandamus.",
 "May a district judge refuse the government's Rule 48(a) motion to dismiss and appoint a private prosecutor because he disagrees with the charging decision?",
 "Government: the decision whether to prosecute belongs to the executive. The judge: Rule 48(a) requires \"leave of court,\" which gives him discretion.",
 "The \"leave of court\" requirement mainly protects defendants from prosecutorial harassment, such as repeatedly charging and dismissing. It does not let a judge override the prosecutor's judgment about whether a charge should go forward. A judge cannot appoint a private prosecutor to pursue a charge the executive has dropped.",
 "Mandamus granted. The district court had to dismiss the civil rights count.",
 "Prosecution is an executive function. A judge who disagrees with charging priorities may not take over that function.",
 "Mandamus granted.", "Dismissal of the remaining count.", "None.",
 "The standard reading of Rule 48(a). Frampton's article (pp. 109–110) questions it. Recent politically charged dismissals have renewed the debate.")
B["oyler"] = br("<i>Oyler v. Boles</i>", P("111–112", "; Class 5 also covered it"),
 "368 U.S. 448 (1962), U.S. Supreme Court. Opinion by Justice Clark.",
 "West Virginia's habitual-offender law mandated life sentences for third-time felons. Oyler showed that only a small fraction of eligible repeat offenders (in class: 79 of 904) were prosecuted as habitual criminals.",
 "Oyler sought habeas corpus. The state courts denied relief.",
 "Does selective enforcement of a habitual-offender law violate equal protection?",
 "Oyler: applying the law to only some offenders is arbitrary. State: prosecutors cannot pursue every case.",
 "The conscious exercise of some selectivity in enforcement is not itself a constitutional violation. Selective enforcement violates equal protection only if it is deliberately based on an unjustifiable standard such as race, religion or another arbitrary classification.",
 "No equal protection violation.",
 "Oyler did not allege that selection was based on any impermissible standard. Underenforcement alone, which may reflect lack of information or resources, is not discrimination.",
 "Affirmed.", "None.", "Justice Douglas dissented on due process grounds concerning notice of the habitual-offender charge.",
 "Sets the basic test that <i>Armstrong</i> applies.")
B["armstrong"] = br("<i>United States v. Armstrong</i>", P("113–118", "; Class 5 also covered it"),
 "517 U.S. 456 (1996), U.S. Supreme Court. Opinion by Chief Justice Rehnquist. Justice Stevens dissented.",
 "Armstrong and others were charged federally with crack cocaine offenses. They moved for discovery on a selective-prosecution claim, offering an affidavit that every one of the 24 crack cases closed by the federal public defender's office that year involved Black defendants, plus affidavits that many non-Black crack offenders were prosecuted in state court, and a newspaper article on harsher federal crack sentences.",
 "The district court ordered discovery and then dismissed when the government refused. The Ninth Circuit en banc affirmed.",
 "What showing must a defendant make to obtain discovery on a claim of racially selective prosecution?",
 "Defendants: the statistics show discriminatory effect. Government: they did not show that similarly situated white defendants could have been, but were not, prosecuted federally.",
 "A selective-prosecution claim requires discriminatory effect and discriminatory purpose. To get discovery, the defendant must produce \"some evidence\" of both, including credible evidence that similarly situated defendants of other races could have been prosecuted but were not.",
 "The defendants' evidence was insufficient to justify discovery.",
 "Prosecutors are presumed to act lawfully. The study did not identify any similarly situated white defendants who went unprosecuted. A demanding standard protects the government from diverting resources and revealing strategy.",
 "Reversed and remanded.", "None for the defendants. The Court has never decided that dismissal is the remedy for selective prosecution (fn. 2).",
 "Justices Souter and Ginsburg concurred, and Justice Breyer concurred in part and in the judgment (their texts are omitted). Justice Stevens dissented: the affidavits were probative, the district court could take notice that non-Black crack offenders exist, and it did not abuse its discretion in ordering discovery.",
 "The \"catch-22\" standard: evidence is needed to get discovery, but discovery may be needed to get the evidence. Successful selective-prosecution claims remain very rare.")
B["yick-wo"] = br("<i>Yick Wo v. Hopkins</i>", P("112", " (excerpt)"),
 "118 U.S. 356 (1886), U.S. Supreme Court. Opinion by Justice Matthews.",
 "A San Francisco ordinance required a permit to operate a laundry in a wooden building. The board granted permits to nearly all non-Chinese applicants but denied all of roughly 200 Chinese applicants. Yick Wo was jailed for operating without a permit.",
 "The California Supreme Court denied habeas corpus.",
 "Does a law neutral on its face violate equal protection if it is administered in a discriminatory way?",
 "Yick Wo: the ordinance was applied to exclude Chinese launderers. City: it was a valid safety regulation.",
 "A law fair on its face but applied \"with an evil eye and an unequal hand,\" so as to make unjust and illegal discriminations between persons in similar circumstances, denies equal protection.",
 "Yick Wo's detention was illegal.",
 "The record showed no reason for the denials other than hostility to the race and nationality of the applicants.",
 "Reversed; Yick Wo discharged.", "Release.", "None.",
 "The foundation of selective-enforcement doctrine, and one of the rare cases where discrimination was proved.")
B["costello"] = br("<i>Costello v. United States</i>", P("146–147"),
 "350 U.S. 359 (1956), U.S. Supreme Court. Opinion by Justice Black.",
 "Frank Costello was indicted for income tax evasion. The grand jury heard only three government agents, who summarized the evidence from many witnesses and documents.",
 "Costello moved to dismiss because the indictment rested only on hearsay. The motion was denied, and he was convicted.",
 "May an indictment be challenged on the ground that the grand jury heard only hearsay?",
 "Costello: the Fifth Amendment requires an indictment based on competent evidence. Government: grand juries have never been bound by trial rules of evidence.",
 "An indictment returned by a legally constituted and unbiased grand jury, if valid on its face, is enough to require trial on the merits. It may not be challenged on the ground that the evidence before the grand jury was inadequate or incompetent.",
 "The hearsay indictment was valid.",
 "The grand jury historically acted without technical rules of evidence. Allowing challenges to the evidence would cause endless delay, effectively a preliminary trial before every trial.",
 "Affirmed.", "None.", "Justice Burton concurred: an indictment should be quashed if the grand jury had no substantial or rationally persuasive evidence before it, and grand jury action may be examined for bias. (Justices Clark and Harlan took no part.)",
 "Federal grand jury presentations commonly use a summary agent witness (as in the <i>Maxwell</i> grand jury, p. 165).")
B["williams"] = br("<i>United States v. Williams</i>", P("149–153"),
 "504 U.S. 36 (1992), U.S. Supreme Court. Opinion by Justice Scalia. Justice Stevens (joined by Blackmun, O'Connor and Thomas in part) dissented.",
 "Williams was indicted for making false statements to banks. He argued the prosecutor withheld substantial exculpatory evidence from the grand jury.",
 "The district court dismissed the indictment under the Tenth Circuit's rule requiring prosecutors to present substantial exculpatory evidence. The Tenth Circuit affirmed.",
 "May a federal court dismiss an indictment because the prosecutor failed to present substantial exculpatory evidence to the grand jury?",
 "Williams: courts' supervisory power lets them require disclosure. Government: courts cannot impose new rules on the grand jury.",
 "Federal courts' supervisory power over grand juries allows them to enforce existing rules of grand jury procedure, not to create new ones. Prosecutors have no judicially enforceable duty to present exculpatory evidence.",
 "The indictment could not be dismissed on that ground.",
 "The grand jury is an independent body, functionally separate from the courts. Its job is to assess whether there is enough to charge, not to weigh both sides. Requiring exculpatory evidence would change its historical role.",
 "Reversed and remanded.", "None.",
 "Justice Stevens dissented: courts may remedy prosecutorial misconduct before the grand jury. A prosecutor need not present all exculpatory evidence, but an indictment may be dismissed if the withheld evidence would plainly preclude a finding of probable cause.",
 "The Justice Manual (§ 9-11.233, p. 163) nonetheless requires federal prosecutors to present substantial evidence that directly negates guilt, as a matter of policy.")
B["nova-scotia"] = br("<i>Bank of Nova Scotia v. United States</i>", P("154–157"),
 "487 U.S. 250 (1988), U.S. Supreme Court. Opinion by Justice Kennedy.",
 "In a tax fraud case, the district court found numerous instances of prosecutorial misconduct before the grand jury, including violating secrecy rules, mistreating witnesses and misleading summaries.",
 "The district court dismissed the indictment. The Tenth Circuit reversed.",
 "May a district court dismiss an indictment for prosecutorial misconduct before the grand jury without finding prejudice?",
 "Defendants: the misconduct was serious and pervasive. Government: dismissal requires a showing that the errors affected the decision to indict.",
 "Before trial, dismissal for grand jury errors requires prejudice: that the violation substantially influenced the grand jury's decision to indict, or grave doubt that the decision was free from such influence. Only fundamental errors such as racial or gender discrimination in selecting grand jurors are presumed prejudicial.",
 "The misconduct did not warrant dismissal.",
 "Courts may not use supervisory power to evade the harmless-error rule of Rule 52(a). Here, the violations were isolated episodes in a 20-month investigation. Even taken together, they raised no grave doubt that they substantially affected the decision to charge, and other remedies (contempt, discipline, a published rebuke) were adequate.",
 "Affirmed.", "None.", "Justice Marshall dissented.",
 "Sets the pretrial standard. <i>Mechanik</i> sets the post-conviction standard. Class 7 discussed recent cases (Broadview Six, Comey) where misconduct may meet it.")
B["mechanik"] = br("<i>United States v. Mechanik</i>", P("158–159"),
 "475 U.S. 66 (1986), U.S. Supreme Court. Opinion by Justice Rehnquist (then an Associate Justice).",
 "Two agents testified together before the grand jury, violating Rule 6(d), which limits who may be present. The defense learned of it during trial.",
 "The district court denied relief after conviction. The Fourth Circuit reversed.",
 "Does a violation of Rule 6(d) before the grand jury require reversal of a conviction after trial?",
 "Defendants: the rule was violated. Government: the trial jury's verdict cured any error.",
 "A petit jury's guilty verdict means there was probable cause to charge, so any error in the grand jury's charging decision is harmless beyond a reasonable doubt.",
 "The conviction stood.",
 "Reversal after a fair trial would impose heavy social costs to remedy an error that the conviction itself shows did not matter.",
 "Reversed in part (the Court of Appeals' order setting aside the conspiracy convictions) and otherwise affirmed.", "None.",
 "Justice Marshall dissented. Justice O'Connor concurred in the judgment.",
 "Makes most grand jury errors unreviewable after conviction. Applied in <i>Harmon</i>.")
B["harmon"] = br("<i>United States v. Harmon</i>", P("160–161"),
 "2014 WL 2465504 (N.D. Cal. 2014). Order of Judge Lucy Koh.",
 "Harmon, a lawyer, was indicted for laundering a client's drug proceeds through her trust account. She claimed the prosecutor knowingly presented perjured testimony to the grand jury.",
 "Her pretrial motion to dismiss was denied, and she was convicted on five counts. She renewed the claim in a motion for acquittal or a new trial.",
 "Does knowing use of perjured testimony before the grand jury require relief after conviction?",
 "Harmon: the prosecutor's misconduct violated due process. Government: the conviction cures any grand jury error.",
 "Knowing presentation of material perjury to a grand jury violates due process (<i>Napue</i>). Before trial, the test is prejudice under <i>Nova Scotia</i>. After conviction, <i>Mechanik</i> makes most grand jury errors harmless. The only structural grand jury errors are racial and gender discrimination in selecting grand jurors.",
 "The new-trial motion was denied.",
 "The trial jury's verdict established probable cause.",
 "Motion denied.", "None.", "None.",
 "Shows how <i>Mechanik</i> forecloses post-trial grand jury claims.")
B["russell"] = br("<i>Russell v. United States</i>", P("178–180"),
 "369 U.S. 749 (1962), U.S. Supreme Court. Opinion by Justice Stewart.",
 "Several witnesses were indicted for refusing to answer questions before a congressional subcommittee. The statute made refusal a crime only if the question was \"pertinent to the question under inquiry,\" but the indictments did not identify the subject under inquiry.",
 "The defendants' pretrial motions to quash the indictments were denied, and they were convicted. The Court of Appeals for the District of Columbia affirmed.",
 "Must an indictment for contempt of Congress identify the subject under inquiry?",
 "Defendants: without it, they could not prepare a defense, and the grand jury may not have found it. Government: a bill of particulars could supply the detail.",
 "An indictment must contain the elements of the offense, fairly inform the defendant of the charge, and allow him to plead the result in bar of a later prosecution. When guilt depends on a specific identification of fact, the indictment must state it. A bill of particulars cannot cure an invalid indictment.",
 "The indictments were insufficient.",
 "The subject under inquiry was the core of criminality. Leaving it out let the prosecutor fill it in at trial, perhaps with a theory the grand jury never considered.",
 "Reversed.", "Dismissal of the indictments.", "Justices Harlan and Clark dissented.",
 "The leading case on the sufficiency of an indictment.")
B["resendiz"] = br("<i>United States v. Resendiz-Ponce</i>", P("181–183"),
 "549 U.S. 102 (2007), U.S. Supreme Court. Opinion by Justice Stevens. Justice Scalia dissented.",
 "Resendiz-Ponce, previously deported, was indicted for attempting to reenter the United States. The indictment did not allege a specific overt act, such as presenting false documents at the border.",
 "The Ninth Circuit held the indictment fatally defective.",
 "Must an indictment for attempted illegal reentry allege a specific overt act?",
 "Defendant: the overt act is an element. Government: the word \"attempt\" implies a substantial step.",
 "The word \"attempt\" in an indictment encompasses both the intent and the substantial step. An indictment that alleges the time and place of the attempt and uses the word \"attempt\" gives adequate notice.",
 "The indictment was sufficient.",
 "Indictments may track statutory language when it sets out the elements, so long as there is enough detail for notice and double jeopardy protection.",
 "Reversed.", "Conviction reinstated.",
 "Justice Scalia dissented: omitting an element is a structural error.",
 "The Court did not decide whether omission of an element is subject to harmless-error review.")
B["stirone"] = br("<i>Stirone v. United States</i>", P("184–186", "; Class 8 also covered it"),
 "361 U.S. 212 (1960), U.S. Supreme Court. Opinion by Justice Black.",
 "Stirone was indicted under the Hobbs Act for extortion that interfered with interstate shipments of sand into a Pennsylvania steel-mill construction project. At trial, the judge also let the jury convict on the theory that the extortion interfered with future shipments of steel out of the mill.",
 "Stirone was convicted. The Third Circuit affirmed.",
 "May a defendant be convicted on a theory of interstate effect not charged in the indictment?",
 "Stirone: he was convicted of a charge the grand jury never made. Government: the variance was harmless.",
 "After an indictment is returned, its charges may not be broadened except by the grand jury itself. When the jury may have convicted on a theory not in the indictment, the indictment has been constructively amended, which is reversible error without a showing of prejudice.",
 "The conviction was reversed.",
 "The grand jury charged interference with sand. The jury may have convicted for interference with steel, a charge the grand jury never considered. The Court did not decide whether future steel shipments could support Hobbs Act jurisdiction.",
 "Reversed.", "Conviction vacated.", "None.",
 "Class 8: it is a \"constructive amendment\" when the defendant wins and a \"variance\" when he loses. Circuit courts often distinguish <i>Stirone</i> (see <i>Samuels</i>).")
B["samuels"] = br("<i>United States v. Samuels</i>", P("187"),
 "2024 WL 177720 (2d Cir. 2024) (summary order).",
 "Samuels argued that the jury instructions constructively amended one count of his indictment.",
 "Appeal from conviction.",
 "Did the instructions constructively amend the indictment?",
 "Samuels: the charge at trial differed from what the grand jury voted. (The government's argument is not in the excerpt.)",
 "A constructive amendment occurs when the charge at trial differs significantly from the charge the grand jury voted: when an element sufficient for conviction is added, or an essential element is altered. Review is de novo.",
 "No constructive amendment.",
 "The packet presents it as an example of how circuit courts distinguish <i>Stirone</i> or pay it little heed.",
 "Affirmed.", "None.", "None.", "None.")
B["miller"] = br("<i>United States v. Miller</i>", P("188–189", "; Class 8 also covered it"),
 "471 U.S. 130 (1985), U.S. Supreme Court. Opinion by Justice Marshall.",
 "Miller was indicted for mail fraud by both arranging a burglary of his business and lying to his insurer about the amount of the loss. At trial, the government proved only the lie about the loss.",
 "The Ninth Circuit reversed, holding that proving a narrower scheme than alleged was a fatal variance.",
 "Is a conviction valid when the proof supports only part of the scheme alleged in the indictment?",
 "Miller: the grand jury might not have indicted on the narrower scheme alone. Government: the proven scheme was fully alleged.",
 "A conviction may rest on proof of a scheme narrower than, and fully included within, the scheme alleged. Narrowing the indictment is not a constructive amendment, as long as the proven offense was clearly set out in the indictment.",
 "The conviction was valid.",
 "The grand jury did charge the narrower fraud. Unlike <i>Stirone</i>, nothing was added. The Court overruled <i>Ex parte Bain</i> (1887) to the extent it treated dropping allegations as an amendment.",
 "Reversed.", "Conviction reinstated.", "None.",
 "Narrowing is permissible; broadening is not.")
B["bell"] = br("<i>Bell v. United States</i>", P("190–191", "; Class 8 also covered it"),
 "349 U.S. 81 (1955), U.S. Supreme Court. Opinion by Justice Frankfurter.",
 "Bell transported two women across state lines in the same trip, in violation of the Mann Act. He pleaded guilty to two counts, one for each woman, and received consecutive sentences of two years and six months on each count.",
 "The Sixth Circuit affirmed.",
 "Is transporting two women on one trip one offense or two?",
 "Bell: the statute punishes the act of transportation. Government: each woman transported is a separate offense.",
 "When Congress has not clearly fixed the \"unit of prosecution,\" doubt is resolved against turning a single transaction into multiple offenses (the rule of lenity).",
 "Only one offense was committed.",
 "The statute's language was ambiguous about whether the unit is the woman or the transportation. Congress must say so clearly to multiply punishment.",
 "Reversed.", "One conviction and sentence.", "Justice Minton, joined by the Chief Justice and Justice Reed, dissented: the statute plainly makes the transportation of each woman a separate offense.",
 "The key case for multiplicity (one offense split into several counts). See the duplicity and multiplicity problems, p. 193.")
B["zafiro"] = br("<i>Zafiro v. United States</i>", P("195–198", "; Class 9 also covered it"),
 "506 U.S. 534 (1993), U.S. Supreme Court. Opinion by Justice O'Connor. Justice Stevens concurred in the judgment.",
 "Four defendants were tried jointly on drug charges. Each claimed ignorance and blamed the others: Zafiro said the drugs in her apartment belonged to her boyfriend, and he said they were hers.",
 "Their motions to sever were denied, and they were convicted. The Seventh Circuit affirmed.",
 "Does Rule 14 require severance whenever codefendants present mutually antagonistic defenses?",
 "Defendants: blame-shifting defenses are inherently prejudicial. Government: limiting instructions protect each defendant.",
 "Mutually antagonistic defenses are not prejudicial in themselves. A court should sever under Rule 14 only when there is a serious risk that a joint trial would compromise a specific trial right of a defendant or prevent the jury from making a reliable judgment about guilt. Severance is left to the trial court's discretion, and limiting instructions often suffice.",
 "No abuse of discretion.",
 "There is a preference for joint trials of defendants indicted together, for efficiency and consistent verdicts. Each defendant here was free to present a defense, and the jury was told to consider each separately.",
 "Affirmed.", "None.", "Justice Stevens: mutually exclusive defenses may require severance in some cases.",
 "Severance for antagonistic defenses is rarely granted. See problems 6 and 7, p. 217.")
B["bruton"] = br("<i>Bruton v. United States</i>", P("199–201", "; Classes 9 and 10 also covered it"),
 "391 U.S. 123 (1968), U.S. Supreme Court. Opinion by Justice Brennan. Justices White and Harlan dissented.",
 "Bruton and Evans were tried jointly for armed postal robbery. A postal inspector testified that Evans confessed that he and Bruton committed the robbery. Evans did not testify. The jury was told to consider the confession only against Evans.",
 "Both were convicted. The Eighth Circuit set aside Evans's conviction (the confession was inadmissible against him) but affirmed Bruton's.",
 "Does admitting a nontestifying codefendant's confession that names the defendant violate the Confrontation Clause despite a limiting instruction?",
 "Bruton: he could not cross-examine Evans. The Solicitor General agreed that the conviction should be reversed on this record. The Eighth Circuit had relied on <i>Delli Paoli</i>'s premise that a clear limiting instruction is enough.",
 "Admission at a joint trial of a nontestifying codefendant's confession that expressly implicates the defendant violates the defendant's right of confrontation, even with a limiting instruction.",
 "Bruton's conviction was reversed.",
 "The risk that the jury will not, or cannot, follow the instruction is too great, and the consequences too vital, to ignore. The Court overruled <i>Delli Paoli v. United States</i> (1957).",
 "Reversed.", "New trial.", "Justice White dissented: juries can follow instructions, and the rule will burden joint trials.",
 "Narrowed by <i>Richardson v. Marsh</i> (1987) and <i>Samia</i> (2023); extended by <i>Gray</i> (1998) to obvious redactions.")
B["gray"] = br("<i>Gray v. Maryland</i>", P("202–204", "; Class 9 also covered it"),
 "523 U.S. 185 (1998), U.S. Supreme Court. Opinion by Justice Breyer. Justice Scalia (joined by Rehnquist, Kennedy and Thomas) dissented.",
 "Bell confessed that he, Gray and another man beat a victim to death. At their joint trial, a detective read the confession with Gray's name replaced by \"deleted\" or a blank. Right after, the prosecutor asked whether the detective then arrested Gray.",
 "The Maryland Court of Appeals upheld Gray's conviction.",
 "Does <i>Bruton</i> apply to a confession redacted by replacing the defendant's name with an obvious blank or the word \"deleted\"?",
 "Gray: the jury could plainly tell whom the blank meant. Maryland: the confession did not name him on its face, as in <i>Richardson v. Marsh</i>.",
 "Redactions that replace a name with an obvious blank, the word \"deleted,\" or a similar symbol are so like unredacted confessions that <i>Bruton</i> applies.",
 "The admission violated Gray's confrontation right.",
 "An obvious deletion points directly at the codefendant and draws the jury's attention to the removed name. The prosecution could instead have used a neutral phrase such as \"me and a few other guys.\"",
 "Vacated and remanded.", "New trial.",
 "Justice Scalia dissented: the confession does not identify Gray without an inference, so <i>Richardson</i> governs and a limiting instruction suffices.",
 "<i>Samia</i> (2023) approved neutral substitutions such as \"the other person.\"")
B["samia"] = br("<i>Samia v. United States</i>", P("205–212", "; Classes 9 and 10 also covered it"),
 "599 U.S. 635 (2023), U.S. Supreme Court. Opinion by Justice Thomas. Justices Kagan, Sotomayor and Jackson dissented.",
 "Samia, Stillwell and Hunter were charged with a murder-for-hire in the Philippines. Stillwell confessed that he drove the van and Samia shot the victim. At their joint trial, an agent described the confession with Samia's name replaced by \"the other person,\" and the jury was told to consider it only against Stillwell.",
 "Samia was convicted. The Second Circuit affirmed.",
 "Does the Confrontation Clause bar a nontestifying codefendant's confession redacted to avoid naming the defendant, with a limiting instruction?",
 "Samia: other evidence made obvious that \"the other person\" was him. Government: the redaction was neutral, and juries follow instructions.",
 "The Confrontation Clause is not violated by admitting a nontestifying codefendant's confession that has been modified to avoid directly identifying the defendant, accompanied by a limiting instruction, even if the jury could infer the defendant's identity from other evidence.",
 "No violation.",
 "Historical practice and the presumption that jurors follow instructions support admission. <i>Bruton</i> is a narrow exception for confessions that directly accuse the defendant. <i>Gray</i> reached only obvious, blank-style redactions.",
 "Affirmed.", "None.",
 "Justice Kagan dissented: the decision lets prosecutors evade <i>Bruton</i> by a word swap, when context makes clear who \"the other person\" is.",
 "Class 10: the doctrine has been significantly weakened from <i>Bruton</i> to <i>Samia</i>.")
B["ricardo-b"] = br("<i>People v. Ricardo B.</i>", P("213–215"),
 "73 N.Y.2d 228 (1989), N.Y. Court of Appeals. Opinion by Judge Simons.",
 "Ricardo B. and Ahrens, allegedly drag racing on Hempstead Turnpike, struck a car turning left and killed its driver. Both were charged with manslaughter and criminally negligent homicide. Ricardo B. had asked a witness to tell police they were \"only doing 55.\" That statement could not be used against Ahrens under <i>Bruton</i>, so Ahrens moved to sever. Instead, the court tried both defendants together before two juries.",
 "Ricardo B. was convicted of criminally negligent homicide and adjudicated a youthful offender. The Appellate Division affirmed.",
 "Is a joint trial with two juries permissible?",
 "Defendant: the dual-jury procedure is inherently prejudicial. People: it avoids <i>Bruton</i> problems while saving resources.",
 "Multiple juries are permissible, within the trial court's discretion, provided the procedure does not prejudice the defendant. Courts should use them cautiously.",
 "No prejudice. The conviction was affirmed.",
 "Most courts and the ABA approve the practice. The juries were kept separate, each could be withdrawn during the other defendant's case, and each deliberated separately.",
 "Affirmed.", "None.", "None noted.",
 "A practical way to avoid <i>Bruton</i> without separate trials.")
B["smith"] = br("<i>Smith v. United States</i>", P("221–222", " (excerpt)"),
 "599 U.S. 236 (2023), U.S. Supreme Court. Opinion by Justice Alito, unanimous.",
 "Smith, an angler, used a website to obtain coordinates of a company's secret fishing spots. He was tried in the Northern District of Florida for stealing trade secrets, though he was in Mobile, Alabama, and the servers were in Orlando.",
 "The Eleventh Circuit agreed that venue was improper but held that the remedy was a new trial in a proper venue, not acquittal.",
 "When a defendant is tried in the wrong venue, does double jeopardy bar retrial?",
 "Smith: improper venue is like insufficient evidence and requires acquittal. Government: retrial in a proper district is allowed.",
 "The Constitution permits retrial when a conviction is reversed because of a trial in an improper venue or before a jury drawn from the wrong district.",
 "Retrial is permitted.",
 "Neither the Venue Clause nor the Vicinage Clause historically required barring retrial. A reversal for improper venue does not resolve guilt or innocence, so it is not an acquittal.",
 "Affirmed.", "Retrial in a proper venue.", "None.",
 "The Venue Clause (Art. III) concerns where trial occurs. The Vicinage Clause (Sixth Amendment) concerns where jurors come from.")
B["cabrales"] = br("<i>United States v. Cabrales</i>", P("223–224", "; Class 10 also covered it"),
 "524 U.S. 1 (1998), U.S. Supreme Court. Opinion by Justice Ginsburg, unanimous.",
 "Drug proceeds from Missouri sales were laundered in Florida, where Cabrales made four $9,500 withdrawals. She was indicted in Missouri for money laundering.",
 "The district court dismissed the laundering counts for improper venue. The Eighth Circuit affirmed.",
 "Is venue for money laundering proper where the drug trafficking that produced the money occurred?",
 "Government: laundering is connected to the Missouri drug crimes. Cabrales: the laundering acts all occurred in Florida.",
 "The place of the crime is determined from the nature of the crime and the location of the acts constituting it. Venue for money laundering lies where the financial transactions occurred, not where the funds were generated.",
 "Venue was improper in Missouri.",
 "The laundering statutes forbid only the financial transactions, which took place entirely in Florida. The earlier drug crimes are not elements of laundering. A conspiracy charge could have been brought in Missouri.",
 "Affirmed.", "Dismissal of the laundering counts in Missouri.", "None.",
 "Congress responded with 18 U.S.C. § 1956(i), allowing venue where the underlying crime could be prosecuted if the defendant moved the proceeds. Class 10 called this the \"verb test.\"")
B["rodriguez-moreno"] = br("<i>United States v. Rodriguez-Moreno</i>", P("225–227"),
 "526 U.S. 275 (1999), U.S. Supreme Court. Opinion by Justice Thomas. Justices Scalia and Stevens dissented.",
 "Rodriguez-Moreno kidnapped a drug middleman in Texas and took him through New Jersey, New York and Maryland. In Maryland he threatened the victim with a gun. He was tried in New Jersey for using a firearm during a crime of violence (18 U.S.C. § 924(c)).",
 "The Third Circuit held venue proper only in Maryland, where the gun was used.",
 "Where is venue proper for using a firearm during a crime of violence?",
 "Defendant: the crime is the use of the gun, which occurred only in Maryland. Government: the kidnapping is an essential element, and it continued through New Jersey.",
 "Courts must identify the conduct constituting the offense (its essential conduct elements) and then the location of that conduct. A § 924(c) offense has two conduct elements, the crime of violence and the use of a firearm, so venue lies in any district where the crime of violence was committed.",
 "Venue was proper in New Jersey.",
 "Kidnapping is a continuing offense committed in every district through which the victim was taken. The firearm offense is tied to it.",
 "Reversed.", "Conviction reinstated.",
 "Justice Scalia dissented: the crime is using a gun, which happened only in Maryland.",
 "The \"essential conduct elements\" test applied in <i>Abouammo</i>.")
B["abouammo"] = br("<i>Abouammo v. United States</i>", P("228–234"),
 "608 U.S. ___ (June 11, 2026), U.S. Supreme Court. Opinion by Justice Kagan.",
 "While at Twitter in San Francisco, Abouammo gave a Saudi official confidential information about dissidents in exchange for $300,000, then moved to Seattle. San Francisco FBI agents interviewed him at his Seattle home. He created a fake invoice upstairs and emailed it to an agent. He was indicted in the Northern District of California for falsifying a record to obstruct an investigation (18 U.S.C. § 1519).",
 "Convicted. The Ninth Circuit affirmed, finding venue proper where the investigation was.",
 "Is venue for a § 1519 falsification charge proper in the district of the obstructed investigation?",
 "Abouammo: the only conduct element, falsifying, happened in Seattle. The government agreed that the crime was complete once the record was falsified. The theory that venue lay in San Francisco, where the falsification was meant to obstruct an investigation, was the Ninth Circuit's.",
 "A defendant charged with violating § 1519 must be tried in the district where the falsification occurred, not where the obstructed investigation was located.",
 "Venue was improper in the Northern District of California.",
 "Under <i>Rodriguez-Moreno</i>, venue follows the conduct constituting the offense. Section 1519 prohibits one act, falsifying a document. Because the government need prove nothing else, the offense is easy to prove but its venue options are confined. The Court called its holding discrete and narrow.",
 "Reversed and remanded.", "Under <i>Smith</i>, the government may retry him in a proper district.", "None noted in the packet excerpt.",
 "The most recent venue decision. Contrast the obstruction statute in the venue problems (§ 1512(i)), which expressly allows venue where the proceeding was to be affected.")
B["ramirez-amaya"] = br("<i>United States v. Ramirez-Amaya</i>", P("235–236"),
 "812 F.2d 813 (2d Cir. 1987).",
 "Ramirez arranged with an undercover FBI agent to fly 500 kilograms of cocaine from Colombia to Westchester County Airport in New York. The agent's plane instead flew a normal route to LaGuardia, passing over the Southern District of New York.",
 "Convicted in the S.D.N.Y. of conspiracy and importation offenses. He appealed on venue.",
 "Does a plane's flight over a district support venue there for importation offenses?",
 "Ramirez: the cocaine landed at LaGuardia, in the Eastern District, so venue for importation was improper in the Southern District. (The government's argument is not stated in the excerpt.)",
 "Venue for a continuing importation offense lies in any district through which the drugs passed, including by air.",
 "Venue in the S.D.N.Y. was proper.",
 "The court would be loath to uphold venue based on a government-controlled flight path that was out of the ordinary, but the plane flew a normal route. Westchester, the conspirators' chosen destination, is in the S.D.N.Y. anyway.",
 "Affirmed.", "None.", "None noted.",
 "Shows how 18 U.S.C. § 3237(a) treats importation as a continuing offense.")
B["hart-williams"] = br("<i>United States v. Hart-Williams</i>", P("237–239"),
 "967 F. Supp. 73 (E.D.N.Y. 1997). Memorandum of Judge Korman.",
 "Hart-Williams was convicted in the E.D.N.Y. of conspiracy to import heroin. He had stayed at a hotel in Queens, where he received calls from a co-conspirator, before taking delivery of heroin in New Jersey. He asked that the jury be told to acquit if venue was not proven.",
 "Post-trial memorandum on the venue instructions.",
 "Is venue an element of the offense that the jury must find beyond a reasonable doubt, with acquittal if it is not proven?",
 "Defendant: venue is like any element. Government: venue concerns only the place of trial.",
 "Venue is not an element of the offense. The government need prove it only by a preponderance, and failure to prove it does not go to guilt, so it never requires an acquittal. At most, a jury could return a special verdict on venue.",
 "No acquittal instruction was required. Judge Korman would treat venue as a question for the court.",
 "Venue concerns where the prosecution may occur, not guilt. Taking it from the jury does not undermine community participation in judging guilt.",
 "Defendant's request denied.", "None.", "None.",
 "Consistent with <i>Smith</i> (2023): improper venue leads to retrial, not acquittal. The opinion also notes the history of Brooklyn and Manhattan as separate districts.")

def C(k, g, t, m, s, src, line, briefs=None): return dict(k=k, g=g, t=t, m=m, s=s, src=src, line=line, briefs=briefs or [k])

ITEMS = {
"courts": [
 C("batchelder", "United States v. Batchelder|Batchelder", "<i>United States v. Batchelder</i>", "U.S. · 1979", "When two statutes cover the same conduct with different penalties, the prosecutor may charge either, absent discrimination.", "Packet pp. 100–101 · Class 4", L1),
 C("attica", "Inmates of Attica v. Rockefeller|Inmates of Attica Correctional Facility v. Rockefeller|Inmates of Attica|Attica", "<i>Inmates of Attica v. Rockefeller</i>", "2d Cir. · 1973", "Courts will not order prosecutors to investigate or bring charges.", "Packet pp. 102–103 · Class 4", L1),
 C("pataki", "Johnson v. Pataki|Pataki v. Johnson|Pataki", "<i>Johnson v. Pataki</i>", "N.Y. · 1997", "The Governor may order the Attorney General to take over (supersede) a district attorney's prosecution of a particular case. Courts will not review that choice, because the Governor must see that the death-penalty statute is applied uniformly across the State.", "Packet pp. 104–106 · Class 5", L1),
 C("in-re-us", "In re United States|In re: United States", "<i>In re United States</i>", "7th Cir. · 2003", "A judge may not refuse the government's motion to dismiss a charge and appoint a private prosecutor because he disagrees with the decision.", "Packet pp. 107–108 · Classes 4 and 8", L2),
 C("oyler", "Oyler v. Boles|Oyler", "<i>Oyler v. Boles</i>", "U.S. · 1962", "Some selectivity in enforcement is constitutional unless based on an unjustifiable standard such as race or religion.", "Packet pp. 111–112 · Class 5", L3),
 C("yick-wo", "Yick Wo v. Hopkins|Yick Wo", "<i>Yick Wo v. Hopkins</i>", "U.S. · 1886", "A neutral law administered to discriminate against people by race denies equal protection.", "Packet p. 117 · Class 5", L3),
 C("armstrong", "United States v. Armstrong|Armstrong", "<i>United States v. Armstrong</i>", "U.S. · 1996", "To get discovery on a selective-prosecution claim, a defendant must show some evidence that similarly situated people of another race were not prosecuted.", "Packet pp. 113–116 · Class 5", L3),
 C("costello", "Costello v. United States|Costello", "<i>Costello v. United States</i>", "U.S. · 1956", "An indictment may rest entirely on hearsay, and courts will not review the adequacy of the evidence before the grand jury.", "Packet pp. 146–147 · Class 6", L4),
 C("williams", "United States v. Williams|Williams", "<i>United States v. Williams</i>", "U.S. · 1992", "Courts cannot require prosecutors to present exculpatory evidence to the grand jury.", "Packet pp. 149–153 · Class 6", L4),
 C("nova-scotia", "Bank of Nova Scotia v. United States|Bank of Nova Scotia|Nova Scotia", "<i>Bank of Nova Scotia v. United States</i>", "U.S. · 1988", "Before trial, grand jury misconduct justifies dismissal only if it substantially influenced the decision to indict.", "Packet pp. 154–157 · Class 7", L4),
 C("mechanik", "United States v. Mechanik|Mechanik", "<i>United States v. Mechanik</i>", "U.S. · 1986", "After a guilty verdict, errors before the grand jury are harmless, because the conviction shows probable cause.", "Packet pp. 158–159 · Class 7", L4),
 C("harmon", "United States v. Harmon|Harmon", "<i>United States v. Harmon</i>", "N.D. Cal. · 2014", "A claim that the prosecutor presented perjury to the grand jury failed after conviction under <i>Mechanik</i>.", "Packet pp. 160–161", L4),
 C("russell", "Russell v. United States|Russell", "<i>Russell v. United States</i>", "U.S. · 1962", "An indictment must state the facts on which guilt depends, and a bill of particulars cannot cure an insufficient indictment.", "Packet pp. 178–180", L5),
 C("resendiz", "United States v. Resendiz-Ponce|Resendiz-Ponce", "<i>United States v. Resendiz-Ponce</i>", "U.S. · 2007", "An indictment that alleges an \"attempt\" with time and place need not spell out a specific overt act.", "Packet pp. 181–183", L5),
 C("stirone", "Stirone v. United States|United States v. Stirone|Stirone", "<i>Stirone v. United States</i>", "U.S. · 1960", "Letting the jury convict on a theory not in the indictment is a constructive amendment and requires reversal.", "Packet pp. 184–186 · Class 8", L5),
 C("samuels", "United States v. Samuels|Samuels", "<i>United States v. Samuels</i>", "2d Cir. · 2024", "An example of a circuit court rejecting a constructive-amendment claim and distinguishing <i>Stirone</i>.", "Packet p. 187 · Class 8", L5),
 C("miller", "United States v. Miller|Miller", "<i>United States v. Miller</i>", "U.S. · 1985", "Proof of a narrower scheme fully included in the indictment is not a constructive amendment.", "Packet pp. 188–189 · Class 8", L5),
 C("bell", "Bell v. United States|United States v. Bell|Bell", "<i>Bell v. United States</i>", "U.S. · 1955", "When Congress has not clearly set the unit of prosecution, one transaction is one offense.", "Packet p. 190 · Class 8", L5),
 C("zafiro", "Zafiro v. United States|Zafiro", "<i>Zafiro v. United States</i>", "U.S. · 1993", "Mutually antagonistic defenses do not require severance unless a joint trial seriously risks a specific trial right or a reliable verdict.", "Packet pp. 195–198 · Class 9", L6),
 C("bruton", "Bruton v. United States|Bruton", "<i>Bruton v. United States</i>", "U.S. · 1968", "A nontestifying codefendant's confession naming the defendant violates confrontation at a joint trial, even with a limiting instruction.", "Packet pp. 199–201 · Class 9", L6),
 C("gray", "Gray v. Maryland|Gray", "<i>Gray v. Maryland</i>", "U.S. · 1998", "Redacting a confession with an obvious blank or \"deleted\" does not avoid <i>Bruton</i>.", "Packet pp. 202–204 · Class 9", L6),
 C("samia", "Samia v. United States|Samia", "<i>Samia v. United States</i>", "U.S. · 2023", "A confession redacted to say \"the other person,\" with a limiting instruction, does not violate confrontation.", "Packet pp. 205–212 · Class 10", L6),
 C("ricardo-b", "People v. Ricardo B.|Ricardo B.", "<i>People v. Ricardo B.</i>", "N.Y. · 1989", "A joint trial with two separate juries is permissible if it does not prejudice the defendant.", "Packet pp. 213–214", L6),
 C("smith", "Smith v. United States|Smith", "<i>Smith v. United States</i>", "U.S. · 2023", "A conviction reversed for improper venue may be retried in a proper district.", "Packet pp. 221–222; Unit 7 pp. 210–216 · Class 23", L7),
 C("cabrales", "United States v. Cabrales|Cabrales", "<i>United States v. Cabrales</i>", "U.S. · 1998", "Venue for money laundering lies where the transactions occurred, not where the dirty money was earned.", "Packet pp. 223–224 · Class 10", L7),
 C("rodriguez-moreno", "United States v. Rodriguez-Moreno|Rodriguez-Moreno", "<i>United States v. Rodriguez-Moreno</i>", "U.S. · 1999", "Venue lies wherever any essential conduct element of the offense occurred.", "Packet pp. 225–227", L7),
 C("abouammo", "Abouammo v. United States|Abouammo", "<i>Abouammo v. United States</i>", "U.S. · 2026", "A charge of falsifying a record to obstruct an investigation must be tried where the falsifying occurred, not where the investigation was.", "Packet pp. 228–234", L7),
 C("ramirez-amaya", "United States v. Ramirez-Amaya|Ramirez-Amaya", "<i>United States v. Ramirez-Amaya</i>", "2d Cir. · 1987", "A drug plane's ordinary flight path over a district supports venue there for importation.", "Packet pp. 235–236", L7),
 C("hart-williams", "United States v. Hart-Williams|Hart-Williams", "<i>United States v. Hart-Williams</i>", "E.D.N.Y. · 1997", "Judge Korman held that venue is not an element, is proved by a preponderance, and need not lead to acquittal. The packet calls this a minority view: most courts treat venue as a jury question that is not subject to harmless error.", "Packet pp. 237–239", L7),
],
"books": [
 dict(k="rule-48a", g="Rule 48(a)", t="Federal Rule of Criminal Procedure 48(a)", m="Federal rule", s="The government may dismiss an indictment only \"with leave of court.\"", src="Supplement · Classes 4 and 8", line=L2, html="""
<dl class="brief-list">
<div><dt>Text</dt><dd>\"The government may, with leave of court, dismiss an indictment, information, or complaint. The government may not dismiss the prosecution during trial without the defendant's consent.\"</dd></div>
<div><dt>Prevailing reading</dt><dd>Leave of court protects the defendant from harassment (charging, dismissing and recharging). It does not let judges second-guess the decision to drop a case (<i>In re United States</i>).</dd></div>
<div><dt>Class 8 example</dt><dd>When the government moved to dismiss a case after learning that a contractor, not the defendant, caused the damage, the defense asked for dismissal with prejudice to prevent recharging. The professor's takeaway: leave of court protects against harassment.</dd></div>
<div><dt>N.Y. comparison</dt><dd>CPL § 210.40 (p. 138) lets a New York judge dismiss an indictment \"in furtherance of justice\" (a <i>Clayton</i> motion), weighing listed factors. A 1970 proposal to add a similar federal power was not adopted.</dd></div>
</dl>"""),
 dict(k="cvra-3771", g="18 U.S.C. § 3771|§ 3771|Crime Victims' Rights Act", t="18 U.S.C. § 3771 (Crime Victims' Rights Act)", m="Federal statute", s="Federal crime victims' rights to notice, to be heard, to confer with the prosecutor and to be told of plea deals, without impairing prosecutorial discretion.", src="Packet p. 139", line=L1, html="""
<dl class="brief-list">
<div><dt>Rights</dt><dd>To be reasonably protected from the accused; to timely notice of proceedings; not to be excluded; to be reasonably heard at release, plea and sentencing; to confer with the government's attorney; to restitution; to proceedings free from unreasonable delay; to fairness and dignity; and to be informed in a timely manner of any plea bargain or deferred prosecution agreement.</dd></div>
<div><dt>Limit</dt><dd>Nothing in the Act impairs the prosecutorial discretion of the Attorney General.</dd></div>
<div><dt>Connection</dt><dd>See the problem asking whether victims should be able to veto charging decisions (p. 142), and Unit 6 (the Epstein non-prosecution agreement).</dd></div>
</dl>"""),
 dict(k="grand-jury-rules", g="Rule 6|Rule 7|Rule 5.1", t="Federal Rules of Criminal Procedure 5.1, 6 and 7(a)–(b)", m="Federal rules", s="Preliminary hearings, grand jury procedure and secrecy, and when an indictment is required.", src="Supplement · Classes 6–7", line=L4, html="""
<dl class="brief-list">
<div><dt>Rule 7(a)</dt><dd>An offense punishable by death or more than one year must be prosecuted by indictment. Misdemeanors may proceed by information.</dd></div>
<div><dt>Rule 7(b)</dt><dd>A defendant may waive indictment in open court and be prosecuted by information.</dd></div>
<div><dt>Rule 6</dt><dd>16 to 23 grand jurors; 12 must concur to indict. Only the prosecutor, the witness, an interpreter and a stenographer may be present (6(d), the rule violated in <i>Mechanik</i>). Secrecy under 6(e), with court-ordered disclosure possible under 6(e)(3)(E).</dd></div>
<div><dt>Rule 5.1</dt><dd>A preliminary hearing before a magistrate is required unless the defendant is indicted first, which is why federal prosecutors usually indict quickly.</dd></div>
</dl>"""),
 dict(k="pleading-rules", g="Rule 12|Rule 7(c)", t="Federal Rules of Criminal Procedure 7(c)–(f) and 12(a)–(e)", m="Federal rules", s="What an indictment must contain, bills of particulars, and pretrial motions for defects in the indictment.", src="Supplement · Classes 7–8", line=L5, html="""
<dl class="brief-list">
<div><dt>Rule 7(c)</dt><dd>The indictment must be a plain, concise and definite written statement of the essential facts constituting the offense, citing the statute.</dd></div>
<div><dt>Rule 7(d)–(f)</dt><dd>Striking surplusage; amending an information (not an indictment); bills of particulars.</dd></div>
<div><dt>Rule 12(b)(3)</dt><dd>Defects in the indictment, including duplicity, multiplicity, lack of specificity and failure to state an offense, must be raised before trial if the basis is reasonably available.</dd></div>
</dl>"""),
 dict(k="joinder-rules", g="Rule 8|Rule 14|Rule 13", t="Federal Rules of Criminal Procedure 8, 13 and 14", m="Federal rules", s="When offenses and defendants may be joined, and when the court may sever them.", src="Supplement · Classes 8–9", line=L6, html="""
<dl class="brief-list">
<div><dt>Rule 8(a)</dt><dd>Offenses may be joined if of the same or similar character, based on the same act or transaction, or connected with or part of a common scheme or plan.</dd></div>
<div><dt>Rule 8(b)</dt><dd>Defendants may be joined if they allegedly participated in the same act or transaction, or the same series of acts or transactions.</dd></div>
<div><dt>Rule 13</dt><dd>The court may order separately charged cases tried together if they could have been joined in one indictment.</dd></div>
<div><dt>Rule 14</dt><dd>If joinder appears to prejudice a party, the court may sever counts or defendants, or give other relief (<i>Zafiro</i>).</dd></div>
</dl>"""),
 dict(k="venue-law", g="Rule 18|Rule 21|18 U.S.C. § 3237|§ 3237", t="Rules 18 and 21; 18 U.S.C. § 3237; 28 U.S.C. § 112", m="Federal rules and statutes", s="Prosecution in the district where the offense was committed, continuing offenses, transfer for prejudice or convenience, and New York's federal districts.", src="Supplement · Packet pp. 240–241 · Class 10", line=L7, html="""
<dl class="brief-list">
<div><dt>Constitution</dt><dd>Article III requires trial in the state where the crime was committed (venue). The Sixth Amendment requires a jury of the state and district (vicinage).</dd></div>
<div><dt>Rule 18</dt><dd>Unless a statute or rule provides otherwise, the government must prosecute in a district where the offense was committed.</dd></div>
<div><dt>§ 3237(a)</dt><dd>An offense begun in one district and completed in another may be prosecuted in any district where it was begun, continued or completed. Offenses involving the mails, interstate commerce or importation are continuing offenses.</dd></div>
<div><dt>Rule 21</dt><dd>Transfer to another district on the defendant's motion for prejudice or for convenience.</dd></div>
<div><dt>28 U.S.C. § 112</dt><dd>New York's four districts. The S.D.N.Y. includes Manhattan, the Bronx and Westchester; the E.D.N.Y. includes Brooklyn, Queens and Staten Island.</dd></div>
</dl>"""),
 dict(k="aba-standards", g="ABA Standards", t="ABA Standards, Standard 3-4.4 (discretion in charging)", m="Professional standards", s="Factors a prosecutor may consider in filing, declining, maintaining and dismissing charges, and diversion.", src="Packet pp. 119–120", line=L1, html="""
<dl class="brief-list">
<div><dt>Content</dt><dd>The prosecutor need not file every charge the evidence supports. Relevant factors include the strength of the case, the seriousness of the offense, the defendant's culpability and history, the views of the victim, collateral consequences, and available alternatives such as diversion.</dd></div>
<div><dt>Improper factors</dt><dd>Partisan or political considerations, personal advantage, and the race, religion, gender or similar characteristics of the accused or the victim.</dd></div>
</dl>"""),
 dict(k="doj-memos", g="Garland memo|Bondi memo", t="DOJ charging memos (Garland 2022; Bondi 2025)", m="Department of Justice policy", s="The 2022 memo reserved mandatory-minimum drug charges for serious cases. The 2025 memo directs prosecutors to charge the most serious readily provable offense.", src="Packet pp. 121–130 · Class 5", line=L1, html="""
<dl class="brief-list">
<div><dt>Garland, Dec. 16, 2022 (drug cases)</dt><dd>Charges carrying mandatory minimums should ordinarily be reserved for cases where other charges would not reflect the seriousness of the conduct. In Title 21 cases, prosecutors should decline to charge the drug quantity that triggers a mandatory minimum if the defendant's conduct involved no violence or threat of violence, no weapon, no drug sales to or with minors, and no death or serious bodily injury; no significant managerial role; no significant ties to a large organization, cartel or violent gang; and no significant history of violence, repeated distribution of significant drug quantities, or illegal firearm possession (p. 122).</dd></div>
<div><dt>Bondi, Feb. 5, 2025 (general policy)</dt><dd>Restores the principle of the 2017 Sessions memo: absent unusual facts, prosecutors should charge the most serious, readily provable offense, including mandatory minimums. Deviations require supervisory approval and written reasons.</dd></div>
<div><dt>Class 5</dt><dd>In practice, recidivist enhancements, gun counts and aggravated identity theft counts are now charged more often than under the Garland memo.</dd></div>
</dl>"""),
 dict(k="bragg-memo", g="Bragg memo|Day One Memo", t="Bragg, \"Day One\" memo", m="Manhattan DA · 2022", s="The Manhattan District Attorney's announced policy of not prosecuting certain low-level offenses.", src="Packet p. 131 · Class 5", line=L1, html="""
<dl class="brief-list">
<div><dt>Content</dt><dd>Lists charges that will not be prosecuted, including marijuana misdemeanors, fare evasion, most trespass, and driving with a suspended license (a collision that causes injury is charged instead as reckless driving, reckless endangerment, assault or a similar offense).</dd></div>
<div><dt>Class 5 debate</dt><dd>Whether prosecutors should publish non-prosecution guidelines. Guidelines are hard to write well, exception clauses make them malleable, and announced thresholds may encourage the conduct they excuse.</dd></div>
</dl>"""),
 dict(k="hyde-amendment", g="Hyde Amendment", t="Hyde Amendment (18 U.S.C. § 3006A note)", m="Federal statute", s="A court may award attorney's fees to a defendant who wins when the government's position was vexatious, frivolous or in bad faith.", src="Packet p. 134", line=L1, html="""
<dl class="brief-list">
<div><dt>Content</dt><dd>In a criminal case where the defendant is not represented by appointed counsel, the court may award a prevailing defendant reasonable attorney's fees and costs if the government's position was \"vexatious, frivolous, or in bad faith,\" unless special circumstances make an award unjust.</dd></div>
<div><dt>Significance</dt><dd>One of the few direct sanctions on abusive charging decisions. Awards are rare.</dd></div>
</dl>"""),
 dict(k="pabon-indictment", t="Indictment in <i>United States v. Pabon-Cruz</i>", m="S.D.N.Y.", s="The grand jury's indictment of the 18-year-old defendant whose complaint appears in Unit 1, including a charge carrying a ten-year minimum that everyone then treated as mandatory.", src="Packet pp. 135–137 · Class 4", line=L1, html="""
<dl class="brief-list">
<div><dt>What it is</dt><dd>The indictment that followed the Unit 1 complaint. It charges advertising and distributing child pornography. The advertising count (§ 2251(c)) was punished under § 2251(d), which then read "fined under this title or imprisoned not less than 10 years" (p. 137). Everyone treated the ten years as mandatory, and the judge imposed it. On appeal, the defense pointed out that the statute said "or," so a prison term was not actually required. On remand, Judge Lynch reduced the sentence to four years. Congress then changed "or" to "and" and raised the minimum to 15 years (now § 2251(e)) (p. 137; Class 4).</dd></div>
<div><dt>Why it is assigned</dt><dd>To show the prosecutor's charge choice: charging the advertising count, rather than only distribution, set a ten-year floor for an 18-year-old defendant.</dd></div>
</dl>"""),
 dict(k="ny-cpl-gj", g="CPL § 190.50|CPL 210.40", t="Federal and New York grand jury compared", m="Chart and statutes", s="New York gives defendants far more grand jury protection than federal law: the right to testify, no hearsay, and judicial review of the evidence.", src="Packet pp. 167, 175 · Class 7", line=L4, html="""
<dl class="brief-list">
<div><dt>Right to testify</dt><dd>Federal: no (<i>Williams</i>). New York: yes (CPL § 190.50).</dd></div>
<div><dt>Hearsay</dt><dd>Federal: allowed (<i>Costello</i>). New York: generally not (CPL § 190.30).</dd></div>
<div><dt>Unconstitutionally obtained evidence</dt><dd>Allowed in both (<i>Calandra</i>).</dd></div>
<div><dt>Exculpatory evidence</dt><dd>Federal: no duty (<i>Williams</i>). New York: limited duty.</dd></div>
<div><dt>Review of the evidence</dt><dd>Federal: none (<i>Costello</i>); post-conviction review barred (<i>Mechanik</i>). New York: the judge inspects the minutes for legal sufficiency (CPL § 210.30), and appellate courts review grand jury misconduct (<i>People v. Wilkins</i>).</dd></div>
<div><dt>Resubmission after a no-bill</dt><dd>Federal: allowed. New York: only with court permission (CPL § 190.75(3)).</dd></div>
<div><dt>Hawaii</dt><dd>Hawaii provides independent grand jury counsel to advise the grand jury (p. 167).</dd></div>
</dl>"""),
],
"commentary": [
 dict(k="jackson-prosecutor", g="The Federal Prosecutor", t="Robert H. Jackson, \"The Federal Prosecutor\"", m="Speech · 1940", s="The Attorney General warned that the prosecutor has more control over life, liberty and reputation than any other person in America.", src="Packet pp. 98–99", line=L1, html="""
<dl class="brief-list">
<div><dt>Main points</dt><dd>Because the prosecutor can choose his defendants, the greatest danger of abuse is picking the person and then searching the law books for an offense. The best protection is a prosecutor who tempers zeal with human kindness, seeks truth rather than victims, and serves the law rather than factional purposes.</dd></div>
<div><dt>Connection</dt><dd>The background for every limit on prosecutorial discretion in this unit, and for vindictive-prosecution claims (Unit 6).</dd></div>
</dl>"""),
 dict(k="frampton", g="Frampton", t="Frampton, \"Why Do Rule 48(a) Dismissals Require 'Leave of Court'?\"", m="73 Stan. L. Rev. Online 28 (2020)", s="History suggests that \"leave of court\" was meant to let judges check dismissals that favored the well-connected, rather than mainly to protect defendants from harassment.", src="Packet pp. 109–110 · Class 4", line=L2, html="""
<dl class="brief-list">
<div><dt>Argument</dt><dd>Courts read \"leave of court\" narrowly as protection against harassment. Frampton's history of the rule's drafting (the <i>Woody</i> case and Judge Yankwich) argues that protecting defendants from harassment was never the rule's principal object. The rule was meant to give judges a modest way to protect the public interest against dismissals that looked like favoritism (pp. 109–110).</dd></div>
<div><dt>Context</dt><dd>Written after the government moved to dismiss the case against Michael Flynn in 2020, which brought the question to prominence.</dd></div>
</dl>"""),
 dict(k="bibas-notes", t="Notes from Bibas, <i>The Need for Prosecutorial Discretion</i>", m="Commentary", s="Some systems (Germany, Italy, West Virginia) nominally require prosecutors to charge every provable crime, and some allow private complaints.", src="Packet p. 132", line=L1, html="""
<dl class="brief-list">
<div><dt>Mandatory prosecution</dt><dd>German and Italian law require prosecutors to act on all crimes with a sufficient factual basis. A West Virginia statute says county prosecutors \"shall\" prosecute all offenders.</dd></div>
<div><dt>Private prosecution</dt><dd>Wisconsin lets a private person, with court approval, file a criminal complaint when a district attorney refuses. West Virginia allows court-approved private complaints for domestic violence.</dd></div>
<div><dt>Connection</dt><dd>Contrasts with the American norm of broad, largely unreviewable discretion (<i>Attica</i>).</dd></div>
</dl>"""),
 dict(k="hurtado-note", g="Hurtado v. California|Hurtado|Lem Woon", t="A Note on <i>Hurtado</i> and <i>Lem Woon</i>", m="U.S. · 1884, 1913", s="The Grand Jury Clause is the only criminal procedure guarantee in the Bill of Rights not applied to the states.", src="Packet p. 145 · Class 6", line=L4, html="""
<dl class="brief-list">
<div><dt><i>Hurtado v. California</i> (1884)</dt><dd>California could prosecute a murder by information after a preliminary hearing, without a grand jury. Due process requires fundamental fairness, not a particular form of charging.</dd></div>
<div><dt><i>Lem Woon v. Oregon</i> (1913)</dt><dd>States need not provide even a preliminary hearing before prosecuting by information.</dd></div>
<div><dt>Today</dt><dd>About half the states require grand jury indictment for some felonies. Others charge by information after a preliminary hearing.</dd></div>
</dl>"""),
 dict(k="calandra-note", g="United States v. Calandra|Calandra", t="A Note on <i>United States v. Calandra</i>", m="U.S. · 1974", s="A grand jury witness may not refuse to answer questions based on evidence obtained in an illegal search.", src="Packet p. 148 · Class 6", line=L4, html="""
<dl class="brief-list">
<div><dt>Holding</dt><dd>The exclusionary rule does not apply to grand jury proceedings. A witness must answer questions based on illegally seized evidence.</dd></div>
<div><dt>Reasoning</dt><dd>Applying the rule would delay and disrupt grand jury investigations, and would add little deterrence beyond excluding the evidence at trial.</dd></div>
</dl>"""),
 dict(k="gj-reform-materials", g="Grand Jury Reform Act", t="Grand jury reform materials", m="Proposals, data and excerpts", s="A proposed grand jury bill of rights, the summary-witness presentation in the Maxwell case, federal grand jury statistics, and a 2015 bill on police-killing cases.", src="Packet pp. 162–174 · Classes 6–7", line=L4, html="""
<dl class="brief-list">
<div><dt><i>Wood v. Georgia</i> (1962) excerpt</dt><dd>The grand jury's historic role as a shield between the accuser and the accused.</dd></div>
<div><dt>Justice Manual § 9-11.233</dt><dd>Despite <i>Williams</i>, DOJ policy requires prosecutors to disclose substantial evidence that directly negates guilt.</dd></div>
<div><dt>Proposed federal grand jury bill of rights</dt><dd>Counsel for witnesses, mandatory disclosure of exculpatory evidence, and similar reforms.</dd></div>
<div><dt>The <i>Maxwell</i> grand juries</dt><dd>Each heard a single law-enforcement summary witness for a day or less, giving abbreviated hearsay accounts of what others said.</dd></div>
<div><dt>Federal grand jury statistics</dt><dd>Grand jury hours and cases filed by year.</dd></div>
<div><dt>Grand Jury Reform Act of 2015 (H.R. 429)</dt><dd>Would have tied federal grant money to a public probable-cause hearing before a judge, presented by a special prosecutor, whenever a local officer kills someone. The hearing would be purely advisory: the local prosecutor would still decide whether to charge and whether to use a grand jury. The bill cited the close relationship between local prosecutors and police (pp. 170–174).</dd></div>
</dl>"""),
 dict(k="venue-papers", t="Defense venue and bill of particulars papers (E.D.N.Y. 2005)", m="Indictment, letter and motions", s="A sample indictment and defense papers seeking a bill of particulars and dismissal of a structuring count for lack of venue under <i>Cabrales</i>.", src="Packet pp. 242–256 · Class 10", line=L7, html="""
<dl class="brief-list">
<div><dt>The indictment</dt><dd>Charges structuring cash deposits to evade reporting requirements and money laundering, brought in the Eastern District of New York.</dd></div>
<div><dt>Bill of particulars</dt><dd>A defense letter and motion asking for dates, amounts and banks for each structured transaction, arguing that voluminous discovery is no substitute for identifying what the government will prove (<i>Bortnovsky</i>, <i>Davidoff</i>).</dd></div>
<div><dt>Venue motion</dt><dd>Argues that under <i>Cabrales</i> and <i>Rodriguez-Moreno</i>, structuring has one essential conduct element, the transactions, which occurred only in Manhattan (S.D.N.Y.). Where the money came from is irrelevant. The papers note Congress's response to <i>Cabrales</i> in § 1956(i).</dd></div>
<div><dt>Why it is assigned</dt><dd>Shows how pleading, duplicity, joinder and venue doctrines are used in practice.</dd></div>
</dl>"""),
],
"lectures": [
 dict(k="class-4", t="Class 4: Prosecutorial discretion", m="Sept 21, 2026", s="The rise of the public prosecutor, charge selection under <i>Batchelder</i>, and how overlapping statutes give prosecutors leverage.", src="Class notes 260921", line=L1, html="""
<h4>Key points</h4>
<ul>
<li>England had no public prosecutor until 1879. New York's practice traces to Dutch colonial prosecutors. Private prosecution in New York City lasted until about the 1850s, and elected prosecutors began in Mississippi (1832) and New York (1846).</li>
<li><i>Batchelder</i>: prosecutors may choose between overlapping statutes. The choice there likely reflected the defendant's record, not punishment for going to trial.</li>
<li>Overlapping statutes give leverage. Example: nearly every location in Manhattan is within 1,000 feet of a school, so the enhanced school-zone drug statute was almost always available.</li>
</ul>"""),
 dict(k="class-5", t="Class 5: Limits on discretion; selective prosecution", m="Sept 23, 2026", s="Charging guidelines, the DOJ memos, and the equal protection limits of <i>Oyler</i>, <i>Yick Wo</i> and <i>Armstrong</i>.", src="Class notes 260923", line=L3, html="""
<h4>Key points</h4>
<ul>
<li>Limits on prosecutors: selective prosecution, vindictive prosecution (genuine animus, and the defendant would not have been prosecuted but for it), supersession by the governor (<i>Pataki</i>), dismissal in the interest of justice, private prosecution, and the grand jury.</li>
<li>Guidelines are useful but hard to write; exception clauses make them malleable. Debate over publishing them, as in the Bragg memo.</li>
<li>Garland (2022) reserved mandatory minimums; the current policy (2025) charges the most serious readily provable offense.</li>
<li><i>Oyler</i>: selectivity alone is not discrimination. <i>Armstrong</i>: discriminatory effect and intent, with a demanding threshold for discovery. The Court has never said dismissal is the remedy.</li>
</ul>"""),
 dict(k="class-6", t="Class 6: The grand jury", m="Sept 28, 2026", s="The grand jury's history, its non-incorporation, and the federal rules on indictment.", src="Class notes 260928", line=L4, html="""
<h4>Key points</h4>
<ul>
<li>Henry II convened the first grand jury in 1166. By the late 17th century, it was seen as a bulwark against royal oppression (refusals to indict, and colonial New York's refusal to indict Peter Zenger).</li>
<li>Presentment (the grand jury initiates) versus indictment (the prosecutor asks).</li>
<li>England abolished the grand jury. The Grand Jury Clause is not incorporated (<i>Hurtado</i>), and many states proceed by information after a preliminary hearing.</li>
<li>Rule 7: felonies require indictment unless waived. <i>Costello</i>, <i>Calandra</i> and <i>Williams</i> limit what courts will review.</li>
</ul>"""),
 dict(k="class-7", t="Class 7: Is the grand jury an effective screen?", m="Sept 30, 2026", s="The traditional answer is no. This year's refusals to indict and findings of grand jury misconduct complicate it.", src="Class notes 260930", line=L4, html="""
<h4>Key points</h4>
<ul>
<li>Traditional view: the grand jury would \"indict a ham sandwich.\" <i>Costello</i>, <i>Calandra</i>, <i>Williams</i>, <i>Nova Scotia</i> and <i>Mechanik</i> leave little to enforce.</li>
<li>This year: many reported refusals to indict in federal cases. The professor called it \"the return of Peter Zenger.\"</li>
<li>Misconduct that may meet <i>Nova Scotia</i>: prosecutors vouching for the case or promising more evidence at trial (Broadview Six, Comey). Courts have begun granting Rule 6(e)(3)(E) motions to disclose the legal instructions given to grand juries.</li>
<li>New York's grand jury rules protect defendants far more than federal rules (p. 175 chart).</li>
</ul>"""),
 dict(k="class-8", t="Class 8: The charging instrument; joinder begins", m="Oct 5, 2026", s="Duplicity and multiplicity, unit of prosecution, and variance versus constructive amendment.", src="Class notes 261005", line=L5, html="""
<h4>Key points</h4>
<ul>
<li>Duplicity: two or more offenses in one count. Its vice is jury unanimity, cured by a unanimity instruction and special verdict. Multiplicity: one offense split into several counts. Its vice is multiple convictions and sentences for one crime. Both are raised before trial under Rule 12(b)(3).</li>
<li>Identify the unit of prosecution: one vehicle in <i>Bell</i> (rule of lenity), one mailbox in <i>Edmonson</i>, and one possession for two guns found in one house (problem B3).</li>
<li>\"Constructive amendment\" when the defendant wins, \"variance\" when he loses. <i>Stirone</i> (broadening to steel) reversed; <i>Miller</i> (narrowing) affirmed.</li>
</ul>"""),
 dict(k="class-9", t="Class 9: Joinder, severance and Bruton", m="Oct 7, 2026", s="Rules 8 and 14, <i>Zafiro</i>'s preference for joint trials, and the <i>Bruton</i> line through <i>Gray</i>.", src="Class notes 261007", line=L6, html="""
<h4>Key points</h4>
<ul>
<li>Rule 8(a) joins offenses; 8(b) joins defendants; Rule 14 permits severance for prejudice.</li>
<li><i>Zafiro</i>: antagonistic defenses alone do not require severance. An alibi defense against a codefendant's consent defense (problem 6) may present a stronger case for severance.</li>
<li>A <i>Bruton</i> problem requires: a joint trial; a confession by A naming B; the confession offered against A; A does not testify; a jury trial.</li>
<li><i>Gray</i>: obvious redactions fail. The professor suggested neutral phrasing, such as \"me and a few other guys.\"</li>
</ul>"""),
 dict(k="class-10", t="Class 10: Bruton recap; venue", m="Oct 12, 2026", s="From <i>Bruton</i> to <i>Samia</i>, and the constitutional and statutory law of venue.", src="Class notes 261012", line=L7, html="""
<h4>Key points</h4>
<ul>
<li>From <i>Bruton</i> (1968) to <i>Samia</i> (2023), the confrontation protection has been significantly weakened.</li>
<li>Venue appears twice in the Constitution (Article III and the Sixth Amendment), a response to British practice of moving trials to England.</li>
<li><i>Cabrales</i>: the \"verb test.\" Venue lies where the conduct element occurred. Prosecutors may keep a conspiracy count where the agreement or an overt act occurred.</li>
<li>Venue problem 1: embezzlement venue lies in Virginia; laundering likely in both Virginia and Florida, because the defendant herself moved the money.</li>
</ul>"""),
],
"problems": [
 dict(k="u2-discretion-problems", t="Prosecutorial discretion problems", m="9 + 2 + 1 + 1 problems", s="Whether to charge in hard cases, whether charging should be reviewable, selective-prosecution claims, a Rule 48(a) dismissal, and victims' veto.", src="Packet pp. 140–142 · Class 4", line=L1, html="""
<dl class="brief-list">
<div><dt>A. General principles</dt><dd>A bill letting affected persons challenge declinations; mandatory published tax-prosecution guidelines; choosing a lesser charge because the greater statute is likely unconstitutional; a domestic stabbing after the victim was pressured to drop charges; uniform charging policies across offices; a shaky cross-racial identification (Uviller); a nonconsensual intimate photo under a felony that requires sex-offender registration; a fabricated rape report; and an unlicensed gun used in self-defense.</dd></div>
<div><dt>B. Selective prosecution</dt><dd>Denying a standard \"violation\" plea to a high school principal; diverting prostitution buyers (all men) while prosecuting sellers (all women) (<i>Salaiscooper v. County of Clark</i>).</dd></div>
<div><dt>C. Rule 48(a)</dt><dd>After a conviction for lying to the FBI, the government moves to dismiss, citing agent misconduct. Must the judge grant it?</dd></div>
<div><dt>D. Victims</dt><dd>Should a victim have a veto over charging?</dd></div>
</dl>"""),
 dict(k="u2-gj-problems", t="Grand jury screening problems", m="3 problems", s="Perjury discovered before the vote, a superseding indictment built on read-in testimony and suppressed records, and whether <i>Estepa</i> survives <i>Williams</i>.", src="Packet p. 176 · Class 6", line=L4, html="""
<dl class="brief-list">
<div><dt>1</dt><dd>The prosecutor learns a witness committed perjury before the vote and does nothing. May the court dismiss after <i>Williams</i>? What if the prosecutor knew beforehand?</dd></div>
<div><dt>2</dt><dd>A superseding indictment based on a new witness, an agent reading the first witness's testimony, and records later suppressed. Must the prosecutor reveal that the first witness is no longer sure? Can grand jury abuse be raised on appeal after conviction (<i>Mechanik</i>)?</dd></div>
<div><dt>3</dt><dd><i>United States v. Estepa</i> (2d Cir. 1972) required prosecutors to tell grand juries when they present hearsay. Does it survive <i>Williams</i>?</dd></div>
</dl>"""),
 dict(k="u2-pleading-problems", t="Pleading problems", m="9 problems", s="Constructive amendment versus variance, and duplicity and multiplicity.", src="Packet pp. 192–193 · Class 8", line=L5, html="""
<dl class="brief-list">
<div><dt>A. Amendment and variance</dt><dd>Different date, place and agency at trial; cocaine instead of heroin; understated liabilities instead of inflated assets; \"adjudicated\" versus \"committed\" in a gun form (<i>United States v. Tucker</i>, 5th Cir. 2022); a knowledge allegation the law does not require; a missing element typed in mid-trial (<i>United States v. Williams</i>, 8th Cir. 2005).</dd></div>
<div><dt>B. Duplicity and multiplicity</dt><dd>Two mail-fraud counts covering seven mailings (<i>Margiotta</i>); five counts for five checks stolen from one mailbox (<i>Edmonson</i>); two felon-in-possession counts for two guns found in one search.</dd></div>
</dl>"""),
 dict(k="u2-joinder-problems", t="Joinder and Bruton problems", m="7 + 6 problems", s="Severing counts and defendants, antagonistic defenses, and redacted codefendant confessions.", src="Packet pp. 216–218 · Classes 8–9", line=L6, html="""
<dl class="brief-list">
<div><dt>A. General principles</dt><dd>Severing a count charging only one defendant; unrelated asylum and sham-marriage counts (<i>Jawara</i>); two murders with different strengths of proof; a defendant who wants to testify on one count only; a codefendant willing to give exculpatory testimony only at a separate trial; alibi versus consent defenses (<i>State v. Emery</i>); and blame-shifting defenses in a murder (<i>People v. Flinner</i>).</dd></div>
<div><dt>B. <i>Bruton</i></dt><dd>Redactions to \"another person\" with linking evidence; \"the other person\" in quoted speech (<i>United States v. Jass</i>); a bench trial (<i>Johnson v. Tennis</i>); a waitress who places both defendants at the planning breakfast; and a redaction naming a cooperating codefendant and \"another person.\"</dd></div>
</dl>"""),
 dict(k="u2-venue-problems", t="Venue problems", m="5 problems", s="Embezzlement and laundering across states, a racketeering murder, a three-bank robbery conspiracy, phone calls facilitating drug sales, and juror intimidation.", src="Packet p. 257 · Class 10", line=L7, html="""
<dl class="brief-list">
<div><dt>1</dt><dd>A teller embezzles in Virginia and launders in Florida. Venue in Virginia for both?</dd></div>
<div><dt>2</dt><dd>A murder in Brooklyn to maintain position in the Latin Kings, charged in Manhattan.</dd></div>
<div><dt>3</dt><dd>A conspiracy formed in Manhattan; robberies in Manhattan, Brooklyn and Connecticut with guns from Pennsylvania and Connecticut. Which crimes and defendants can be tried where?</dd></div>
<div><dt>4</dt><dd>Calls from Utah facilitating drug distribution in Wyoming (<i>Acosta-Gallardo</i>).</dd></div>
<div><dt>5</dt><dd>A threat left at a juror's Connecticut home in an S.D.N.Y. case, under § 1512(i).</dd></div>
</dl>"""),
],
}

SYN_ADD = [
 ("u2-l4", "United States v. Mechanik", "United States v. Harmon", "N.D. Cal. 2014", "applies", "Even knowing use of perjury before the grand jury does not upset a conviction, because the trial verdict makes the error harmless.", "<i>Mechanik</i> closes off most grand jury claims after trial."),
 ("u2-l5", "Stirone v. United States", "United States v. Samuels", "2d Cir. 2024", "limits", "A constructive amendment requires that the charge at trial differ significantly from the one the grand jury voted.", "Lower courts often distinguish <i>Stirone</i>."),
 ("u2-l6", "Samia v. United States", "People v. Ricardo B.", "N.Y. 1989", "applies", "A joint trial with two juries, one for each defendant, is permissible if it causes no prejudice.", "Dual juries avoid <i>Bruton</i> without separate trials."),
 ("u2-l7", "United States v. Rodriguez-Moreno", "United States v. Ramirez-Amaya", "2d Cir. 1987", "applies", "Importation is a continuing offense, so venue lies in a district the drug plane flew over on its ordinary route.", "Continuing offenses can be tried wherever they passed."),
 ("u2-l7", "Smith v. United States", "United States v. Hart-Williams", "E.D.N.Y. 1997", "clarifies", "Venue is not an element. The government proves it by a preponderance, and failure of proof never means acquittal.", "Venue is about where to try the case, not guilt."),
]

OVERVIEW = """
<p class="ov-lede">Once a person is arrested, someone must decide what, if anything, to charge. This unit covers the prosecutor's nearly unreviewable discretion, the grand jury that is supposed to check it, what the indictment must say, which charges and defendants may be tried together, and where the trial must take place.</p>
<div class="ov-grid">
  <section>
    <h4>What the unit covers</h4>
    <ul>
      <li><b>Prosecutorial discretion.</b> Prosecutors may choose among overlapping statutes (<i>Batchelder</i>), and courts will not order them to prosecute (<i>Attica</i>) or, usually, refuse their dismissals (<i>In re United States</i>, Rule 48(a)). The limits are equal protection (<i>Yick Wo</i>, <i>Oyler</i>, <i>Armstrong</i>), supersession within the executive (<i>Pataki</i>), and internal policy (the DOJ memos).</li>
      <li><b>The grand jury.</b> Not required of the states (<i>Hurtado</i>). In federal court it may indict on hearsay (<i>Costello</i>) or illegally obtained evidence (<i>Calandra</i>), need not hear exculpatory evidence (<i>Williams</i>), and its errors rarely lead to dismissal (<i>Nova Scotia</i>, <i>Mechanik</i>).</li>
      <li><b>The indictment.</b> It must state the elements and key facts (<i>Russell</i>). The trial may narrow it (<i>Miller</i>) but not broaden it (<i>Stirone</i>). Duplicity and multiplicity depend on the unit of prosecution (<i>Bell</i>).</li>
      <li><b>Joinder.</b> Joint trials are favored (<i>Zafiro</i>). A nontestifying codefendant's confession naming the defendant violates confrontation (<i>Bruton</i>) unless neutrally redacted (<i>Gray</i>, <i>Samia</i>).</li>
      <li><b>Venue.</b> Trial belongs where the essential conduct occurred (<i>Cabrales</i>, <i>Rodriguez-Moreno</i>, <i>Abouammo</i>). Improper venue means retrial, not acquittal (<i>Smith</i>).</li>
    </ul>
  </section>
  <section>
    <h4>Questions to be ready for</h4>
    <ul>
      <li>What must a defendant show to get discovery on a selective-prosecution claim?</li>
      <li>Which grand jury errors can be raised before trial, and which survive conviction?</li>
      <li>Is a change between indictment and proof a constructive amendment or a mere variance?</li>
      <li>Is a redacted confession admissible at a joint trial after <i>Samia</i>?</li>
      <li>What is the verb (the essential conduct) of the offense, and where did it happen?</li>
      <li>Policy: should charging be more reviewable? Is the grand jury worth keeping?</li>
    </ul>
  </section>
</div>
<p class="ov-lines"><span class="ov-label">Synthesis</span><a class="goto" href="#u2-l1">Review of charging</a><a class="goto" href="#u2-l2">Rule 48(a) dismissals</a><a class="goto" href="#u2-l3">Selective prosecution</a><a class="goto" href="#u2-l4">Grand jury</a><a class="goto" href="#u2-l5">The indictment</a><a class="goto" href="#u2-l6">Joint trials</a><a class="goto" href="#u2-l7">Venue</a></p>
"""

# Basis notes corrected by the provenance review (Dec 2026)
B['in-re-us']["basis"] = 'Written from the packet text (Unit 2 pp. 107–108); Class 4 covered it, and Class 8 opened with another Rule 48(a) example.'
B['yick-wo']["basis"] = 'Written from the packet excerpt (Unit 2 p. 117; also described in <i>Armstrong</i>, p. 114); Class 5 also covered it.'
B['armstrong']["basis"] = 'Written from the packet text (Unit 2 pp. 113–116); Class 5 also covered it.'
B['bell']["basis"] = 'Written from the packet text (Unit 2 p. 190); Class 8 also covered it.'
B['ricardo-b']["basis"] = 'Written from the packet text (Unit 2 pp. 213–214).'
B['smith']["basis"] = 'Written from the packet text: the Venue and Vicinage Clause excerpt (Unit 2 pp. 221–222) and the fuller opinion with the facts and double jeopardy discussion (Unit 7 pp. 210–216). Class 23 applied it.'
