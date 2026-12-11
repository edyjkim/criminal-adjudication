# Unit 6 materials: cards and drawer content.
# Brief fields follow the 12-part framework used for the Erlinger brief.
FIELDS = ["Citation and court", "Facts", "Procedural posture", "Issue", "Arguments of the parties",
          "Rule", "Holding", "Reasoning", "Disposition", "Remedy", "Separate opinions", "Subsequent history"]

GK = "Written from general knowledge of the case. The packet pages are scanned, so check this against the packet."
GKN = "Written from general knowledge of the case and the class notes. The packet pages are scanned."
PK = "Written from the packet text and the class notes."

L_VALID, L_PRESS, L_PROM, L_DISC = "u6-l-valid", "u6-l-pressure", "u6-l-promises", "u6-l-disclosure"
LINE_NAME = {L_VALID: "What makes a guilty plea valid?", L_PRESS: "How much pressure can the government apply?",
             L_PROM: "Broken plea promises", L_DISC: "What the defendant must be told"}

B = {}  # briefs by key

B["boykin"] = dict(name="<i>Boykin v. Alabama</i>", basis=GK, f=[
 "395 U.S. 238 (1969), U.S. Supreme Court. Opinion by Justice Douglas. Justices Harlan and Black dissented.",
 "Boykin, 27, pleaded guilty to five charges of armed robbery in Alabama. The judge asked him no questions about the plea, and Boykin said nothing. Under Alabama law a jury then fixed the sentence, and it imposed death on each count.",
 "The Alabama Supreme Court affirmed. The Supreme Court agreed to hear the case.",
 "May a court accept a guilty plea when the record does not show that the defendant entered it voluntarily and with understanding?",
 "Boykin: the death sentences were cruel and unusual, and the plea was taken without any inquiry. Alabama: nothing suggested the plea was involuntary.",
 "A guilty plea waives the privilege against self-incrimination, the right to a jury trial and the right to confront one's accusers. A court cannot presume that waiver from a silent record.",
 "It was plain error, an error so obvious that a court must correct it even without an objection, for the judge to accept the plea without an affirmative showing that it was intelligent and voluntary.",
 "A guilty plea is itself a conviction, so it demands the same care as a trial. A record of the judge's questioning also prevents later disputes about what the defendant understood.",
 "Reversed.",
 "Boykin's conviction was set aside, so he could plead again or go to trial.",
 "Justice Harlan, joined by Justice Black, dissented. In his view the Court had imposed the federal Rule 11 procedure on the states without constitutional basis, and Boykin had never claimed his plea was involuntary.",
 "<i>Brady v. United States</i> (1970) restated the voluntary-and-intelligent standard. <i>Parke v. Raley</i> (1992) held that the silent-record rule does not apply when a prior conviction is challenged later, at sentencing for a new crime."])

B["alford"] = dict(name="<i>North Carolina v. Alford</i>", basis="Written from general knowledge of the case and the Class 21 notes. The packet pages (pp. 103–104) are scanned.", f=[
 "400 U.S. 25 (1970), U.S. Supreme Court. Opinion by Justice White. Justice Brennan, joined by Justices Douglas and Marshall, dissented.",
 "Alford was charged with first-degree murder, which could carry death. The witnesses his lawyer interviewed did not support his innocence and gave strong evidence of guilt. He pleaded guilty to second-degree murder and received 30 years, while telling the court he had not committed the killing and was pleading only to avoid death.",
 "State courts denied post-conviction relief, and a federal district court denied habeas. The Fourth Circuit reversed, holding the plea involuntary because it was driven by fear of the death penalty.",
 "May a court accept a guilty plea from a defendant who insists he is innocent?",
 "North Carolina: the plea was a voluntary, informed choice among the options available. Alford: the plea was the product of fear of death and was entered while he denied guilt.",
 "A plea is valid if it is a voluntary and intelligent choice among the defendant's alternatives. An express admission of guilt is not required when the record strongly shows guilt.",
 "The plea was valid. A court may accept a guilty plea accompanied by a claim of innocence when the defendant intelligently concludes that pleading is in his interest and the record strongly supports guilt.",
 "Pleas of <i>nolo contendere</i> (no contest) already allow conviction without an admission of guilt. A defendant may reasonably choose a certain sentence over the risk of death, and <i>Brady</i> holds that avoiding a possible death sentence does not make a plea involuntary.",
 "Vacated and remanded.",
 "Alford's conviction and sentence stood.",
 "Justice Brennan, dissenting: a plea entered out of fear of an unconstitutional death penalty scheme is not voluntary. Justice Black concurred separately.",
 "The Court noted that a defendant has no constitutional right to have an <i>Alford</i> plea accepted, and that states and judges may refuse such pleas. In Class 21, an <i>Alford</i> plea was contrasted with a \"fictional\" plea to an offense with no factual basis."])

B["werker"] = dict(name="<i>United States v. Werker</i>", basis=PK + " Parts of the opinion are on scanned pages.", f=[
 "535 F.2d 198 (2d Cir. 1976). Opinion by Judge Lumbard. Judge Waterman concurred in the result.",
 "Santos-Figueroa was charged with attempted armed bank robbery after a guard was shot. The prosecutor followed the Southern District of New York's policy of not bargaining over sentences and refused to recommend a 10-year maximum. Judge Werker then offered to tell the defendant, before he decided whether to plead, what sentence he would impose if he pleaded guilty.",
 "The government petitioned the Second Circuit for a writ of mandamus, an order directing a lower court judge to act or stop acting.",
 "May a federal trial judge tell a defendant, before a guilty plea, what sentence the judge would impose?",
 "Government: the judge's offer is a form of participation in plea bargaining, which Rule 11 forbids. Judge Werker: giving the defendant this information lets him plead on an informed basis.",
 "Rule 11 (then 11(e)(1), now 11(c)(1)) bars the court from participating in plea discussions.",
 "Petition granted. The judge may not communicate the likely sentence to any defendant before the entry of a guilty plea.",
 "A judge who signals a sentence before a plea becomes a party to the bargain. That pressures the defendant, compromises the judge's neutrality if the case goes to trial, and frustrates Rule 11's approach of separating bargaining from the court.",
 "Mandamus granted.",
 "The district judge was ordered not to tell any defendant in the case, directly or indirectly, what sentence he would impose before a guilty plea.",
 "None noted in the readable text.",
 "The ban on judicial participation remains in Rule 11(c)(1). Many states, including New York, allow judges to take part in plea talks, as discussed in Class 24."])

B["jackson"] = dict(name="<i>United States v. Jackson</i>", basis="Written from the packet note (pp. 112–113) and the Class 22 notes, with procedural details from general knowledge.", f=[
 "390 U.S. 570 (1968), U.S. Supreme Court. Opinion by Justice Stewart. Justice White, joined by Justice Black, dissented. (The packet note cites it as 380 U.S.; the correct volume is 390.)",
 "The Federal Kidnapping Act allowed a death sentence only if a jury recommended it. A defendant who pleaded guilty, or waived a jury and was tried by a judge, faced at most life imprisonment.",
 "The district court dismissed the kidnapping count, holding the statute unconstitutional. The government appealed directly to the Supreme Court.",
 "Does a statute that reserves the death penalty for defendants who insist on a jury trial unconstitutionally burden the right to a jury trial?",
 "Government: the provision should be read to avoid the problem, and judges can screen out coerced pleas. Defendants: the scheme punishes the choice to go to trial.",
 "A law may not needlessly penalize the assertion of a constitutional right. A burden is needless if the government's goal can be achieved without it.",
 "The death penalty clause was unconstitutional because its inevitable effect was to discourage defendants from claiming the Fifth Amendment right not to plead guilty and the Sixth Amendment right to a jury trial. The rest of the statute survived.",
 "Congress's goal of limiting death to cases a jury approves could be achieved without penalizing defendants who go to trial. Relying on <i>Griffin</i>, which forbade penalizing a defendant's silence, the Court held the penalty needless.",
 "Reversed.",
 "Severance: the death clause was cut out and the rest of the statute enforced.",
 "Justice White, dissenting: the right answer was to scrutinize individual pleas for coercion, not strike down the penalty.",
 "<i>Brady v. United States</i> (1970), written by Justice White, held that pleas entered under the same statute were not invalid for that reason. In Class 22, the government's brief was read as warning that <i>Jackson</i>'s logic threatened all plea bargaining."])

B["brady"] = dict(name="<i>Brady v. United States</i>", basis="Written from the packet note (pp. 112–115) and the Class 22 notes, with procedural details from general knowledge.", f=[
 "397 U.S. 742 (1970), U.S. Supreme Court. Opinion by Justice White. Justice Brennan, joined by Justices Douglas and Marshall, wrote separately.",
 "Brady was charged under the Federal Kidnapping Act, which then allowed death on a jury's recommendation. After learning that his co-defendant had confessed and would testify against him, he pleaded guilty and was sentenced to 30 years.",
 "In 1967, before <i>Jackson</i> was decided, Brady sought relief under 28 U.S.C. § 2255 (the federal post-conviction statute), arguing that the statute had coerced his plea. The district court denied relief, and the Tenth Circuit affirmed.",
 "Is a guilty plea invalid because it was entered to avoid the possibility of a death sentence that <i>Jackson</i> later struck down?",
 "Brady: the statute that <i>Jackson</i> held unconstitutional coerced his plea. Government: the plea was voluntary and intelligent and made with counsel.",
 "Judge Tuttle's standard from <i>Shelton</i>: a plea by one fully aware of its direct consequences stands unless induced by threats, misrepresentation (including unfulfilled promises), or promises improper by nature, such as bribes.",
 "A guilty plea is not invalid merely because it was entered to avoid a possible death penalty. Brady's plea was voluntary and intelligent.",
 "<i>Jackson</i> did not create a new standard for pleas. The state may give a benefit to a defendant who gives the state a benefit by pleading. A contrary rule would require forbidding guilty pleas altogether.",
 "Affirmed.",
 "None. The conviction stood.",
 "Justice Brennan: the result is that defendants who resisted the unconstitutional pressure got relief, while those who gave in got none.",
 "The Court's statement that pleas are valid if voluntary and intelligent, with counsel, frames <i>Bordenkircher</i>. In Class 22 this was read as giving plea bargaining broad protection from constitutional challenge."])

B["pearce"] = dict(name="<i>North Carolina v. Pearce</i>", basis=GKN, f=[
 "395 U.S. 711 (1969), U.S. Supreme Court. Opinion by Justice Stewart. Justices Black and Harlan wrote separately, and Justice White concurred in part.",
 "Two consolidated cases. Pearce and Rice each won a new trial on appeal, were convicted again, and received longer total sentences than the first time.",
 "Federal courts granted habeas relief in both cases, and the courts of appeals affirmed.",
 "Does the Constitution limit a harsher sentence after a defendant wins a new trial and is convicted again?",
 "The states: a new trial wipes the slate clean, so the judge may sentence afresh. The defendants: a harsher sentence punishes them for appealing.",
 "Due process forbids vindictiveness against a defendant for successfully attacking his first conviction. To ensure its absence, when a judge imposes a more severe sentence after a new trial, the reasons must appear on the record and must rest on objective information about the defendant's conduct after the original sentencing. Time already served must be credited.",
 "A harsher sentence on retrial is not barred in itself, but it is presumed vindictive unless the judge justifies it with the defendant's later conduct.",
 "The fear of a harsher sentence would deter defendants from exercising the right to appeal. Because actual vindictiveness is hard to prove, a prophylactic rule (a protective rule that applies without proof of a violation) is needed.",
 "Affirmed.",
 "The habeas grants stood.",
 "Justice Black: the record requirement is a rule the Court made up without constitutional basis. Justice White: the test should be any new information, not only new conduct.",
 "<i>Wasman</i> (1984) and <i>McCullough</i> (1986) broadened it to allow any new information. <i>Alabama v. Smith</i> (1989) held that no presumption applies when the first sentence followed a guilty plea."])

B["perry"] = dict(name="<i>Blackledge v. Perry</i>", basis=GKN, f=[
 "417 U.S. 21 (1974), U.S. Supreme Court. Opinion by Justice Stewart. Justice Rehnquist dissented.",
 "Perry, a North Carolina prisoner, was convicted in District Court of misdemeanor assault with a deadly weapon after a fight with another inmate. He used his right to a trial de novo (a completely new trial) in Superior Court. The prosecutor then obtained a felony indictment for the same conduct, and Perry pleaded guilty to it.",
 "A federal court granted habeas relief, and the Fourth Circuit affirmed.",
 "May a prosecutor bring a more serious charge after a defendant uses his right to a new trial?",
 "Perry: the felony charge punished him for seeking a new trial. North Carolina: the prosecutor was free to charge as the facts allowed, and Perry's guilty plea waived the claim.",
 "Due process bars a prosecutor from responding to a defendant's exercise of a procedural right by bringing a more serious charge, where there is a realistic likelihood of vindictiveness. Proof of actual bad faith is not required.",
 "The felony indictment violated due process. Perry's later guilty plea did not bar the claim, because the claim went to the state's power to prosecute him at all.",
 "The <i>Pearce</i> reasoning applies to prosecutors. A defendant should not have to fear that seeking a new trial will bring a higher charge.",
 "Affirmed.",
 "Perry's felony conviction was set aside.",
 "Justice Rehnquist dissented.",
 "<i>Bordenkircher</i> (1978) held that the same logic does not apply to the give and take of plea bargaining. <i>Goodwin</i> (1982) held it does not apply to charges added before trial."])

B["bordenkircher"] = dict(name="<i>Bordenkircher v. Hayes</i>", basis="Written from the Class 22 notes and general knowledge of the case. The packet pages are scanned.", f=[
 "434 U.S. 357 (1978), U.S. Supreme Court. Opinion by Justice Stewart, 5–4. Justice Blackmun, joined by Justices Brennan and Marshall, dissented. Justice Powell dissented separately.",
 "Hayes was charged in Kentucky with uttering a forged check for $88.30, punishable by 2 to 10 years. He had two prior felony convictions. The prosecutor offered to recommend 5 years if Hayes pleaded guilty. If he refused, the prosecutor would seek an indictment under the habitual-offender act, which carried a mandatory life sentence. Hayes refused, was indicted as a habitual offender, was convicted, and received life.",
 "Kentucky courts affirmed. A federal district court denied habeas. The Sixth Circuit granted relief, applying <i>Pearce</i> and <i>Perry</i>.",
 "Does a prosecutor violate due process by carrying out a threat, made during plea negotiations, to bring more serious charges if the defendant does not plead guilty?",
 "Hayes: the added charge punished him for insisting on a trial, just as in <i>Perry</i>. Kentucky: this was ordinary plea bargaining, and the habitual-offender charge was fully supported by the facts.",
 "To punish a person for doing what the law allows is a due process violation. But in the give and take of plea bargaining there is no element of punishment so long as the defendant is free to accept or reject the offer.",
 "No due process violation. A prosecutor may threaten, and then bring, more serious charges supported by probable cause when a defendant refuses to plead guilty, if the threat was made openly during plea negotiations.",
 "Plea bargaining is legitimate, and persuading a defendant to give up the right to trial is its point. Confronting a defendant with the risk of more severe punishment is an inevitable part of any system that encourages pleas. Prosecutors have broad discretion over charges supported by probable cause.",
 "Reversed.",
 "None. The life sentence stood.",
 "Justice Blackmun: this is the vindictiveness <i>Perry</i> forbids, and a prosecutor should be held to the charges first brought. Justice Powell: the prosecutor's own first judgment showed that life was unreasonable for this offense.",
 "Footnote 8 reserved whether offers of leniency to third parties, such as relatives, are permissible. Lower courts now allow them. <i>Goodwin</i> (1982) extended the reasoning to charges added before trial."])

B["wasman"] = dict(name="<i>Wasman v. United States</i>", basis="Written from the packet note (p. 123), with procedural details from general knowledge.", f=[
 "468 U.S. 559 (1984), U.S. Supreme Court. Opinion by Chief Justice Burger.",
 "Wasman was convicted, won a new trial on appeal, and was convicted again. Between the two sentencings he was convicted of another crime, and the judge gave him a longer sentence the second time, citing that conviction.",
 "The court of appeals affirmed the longer sentence. The Supreme Court agreed to hear the case.",
 "May a judge rely on events after the first sentencing, other than the defendant's own conduct, to justify a harsher sentence after retrial?",
 "Wasman: <i>Pearce</i> permits only conduct after the first sentencing, and the conduct behind his new conviction occurred earlier. Government: the conviction itself was a new, objective event.",
 "After a retrial and reconviction, a judge may justify a harsher sentence by affirmatively identifying relevant conduct or events that occurred after the original sentencing.",
 "The intervening conviction justified the longer sentence.",
 "The purpose of <i>Pearce</i> is to prevent vindictiveness, and an objective new event rebuts any inference of it. The Court adopted the broader test Justice White proposed in <i>Pearce</i>.",
 "Affirmed.",
 "None.",
 "Not covered in the packet note.",
 "<i>Texas v. McCullough</i> (1986) narrowed when the presumption applies at all."])

B["mccullough"] = dict(name="<i>Texas v. McCullough</i>", basis="Written from the packet note (p. 123), with procedural details from general knowledge.", f=[
 "475 U.S. 134 (1986), U.S. Supreme Court. Opinion by Chief Justice Burger. (The packet note cites 473 U.S.; the correct volume is 475.)",
 "A Texas jury convicted McCullough of murder and sentenced him to 20 years. The trial judge granted his motion for a new trial because of prosecutorial misconduct. At the retrial, before the same judge, he was convicted again and chose to be sentenced by the judge, who imposed 50 years. She cited new testimony that McCullough himself had slashed the victim's throat, and new information that he had been released from prison four months before the murder.",
 "The Texas Court of Criminal Appeals held that the longer sentence violated <i>Pearce</i>. The Supreme Court agreed to hear the case.",
 "Does the <i>Pearce</i> presumption of vindictiveness apply when the judge who imposes the harsher sentence is the one who granted the new trial, and a jury set the first sentence?",
 "Texas: the judge had no reason to be vindictive, and she relied on new information. McCullough: <i>Pearce</i> requires new conduct after the first sentencing.",
 "The <i>Pearce</i> presumption applies only where there is a reasonable likelihood of actual vindictiveness. The defendant may still prove actual vindictiveness.",
 "No presumption applied, and in any event the new information justified the longer sentence.",
 "The judge herself granted the new trial, so she had no motive for self-vindication. Different sentencers (a jury and then a judge) imposed the two sentences. And the increase rested on objective information not available at the first sentencing.",
 "Reversed.",
 "None. The 50-year sentence stood.",
 "Not covered in the packet note.",
 "Followed by <i>Alabama v. Smith</i> (1989)."])

B["goodwin"] = dict(name="<i>United States v. Goodwin</i>", basis="Written from the packet note (p. 124), with facts and procedural details from general knowledge.", f=[
 "457 U.S. 368 (1982), U.S. Supreme Court. Opinion by Justice Stevens. Justice Brennan, joined by Justice Marshall, dissented.",
 "Goodwin was stopped for speeding on a federal parkway in Maryland and fled, striking an officer with his car. He was charged with misdemeanors. After plea talks broke down, he asked for a jury trial. A new prosecutor then obtained a felony indictment for the same incident, and Goodwin was convicted.",
 "The Fourth Circuit reversed, holding that a presumption of vindictiveness applied and the prosecutor had not shown objective reasons for the added charge.",
 "Is a prosecutor presumed vindictive when he adds a felony charge before trial after the defendant demands a jury?",
 "Goodwin: the added charge penalized his jury demand, as in <i>Perry</i>. Government: before trial a prosecutor's view of the case is still developing.",
 "A presumption of vindictiveness applies only where there is a realistic likelihood of it. Before trial a prosecutor should remain free to exercise broad discretion over charges.",
 "No presumption applied. Because Goodwin could not prove actual vindictiveness, there was no due process violation.",
 "Before trial, a prosecutor may discover new information or reassess the case, and a defendant's pretrial motions are routine and unlikely to provoke retaliation. <i>Pearce</i> and <i>Perry</i> involved action after trial.",
 "Reversed.",
 "None. The felony conviction stood.",
 "Justices Brennan and Marshall: <i>Bordenkircher</i> involved the give and take of plea bargaining and did not suggest that a pretrial increase in charges in response to a jury demand is safe from a presumption of vindictiveness.",
 "Together with <i>Bordenkircher</i>, it leaves little room for vindictiveness claims against pretrial charging decisions."])

B["santobello"] = dict(name="<i>Santobello v. New York</i>", basis="Written from the Class 24 notes and general knowledge of the case. The packet pages (pp. 126–127) are scanned.", f=[
 "404 U.S. 257 (1971), U.S. Supreme Court. Opinion by Chief Justice Burger. Justice Douglas concurred. Justice Marshall, joined by Justices Brennan and Stewart, concurred in part and dissented in part.",
 "Santobello was charged in New York with two gambling felonies. He agreed to plead guilty to a lesser offense carrying a maximum of one year, and the prosecutor promised to make no sentencing recommendation. At sentencing months later, a new prosecutor, unaware of the promise, recommended the maximum. The judge said the recommendation did not influence him and imposed one year.",
 "The Appellate Division affirmed. The Supreme Court agreed to hear the case.",
 "Is a defendant entitled to relief when the prosecutor breaks a plea promise, even if the judge says the breach did not affect the sentence?",
 "Santobello: the broken promise made his plea unfair. New York: the breach was inadvertent and harmless, because the judge was not influenced.",
 "When a plea rests in any significant degree on a promise of the prosecutor, so that it can be said to be part of the inducement, the promise must be fulfilled.",
 "Santobello was entitled to relief, whether or not the judge was influenced.",
 "Plea bargaining is essential to the system, and it depends on the government keeping its word. The prosecutor's office is bound even when a different prosecutor handles the case.",
 "Vacated and remanded.",
 "The state court was to decide between specific performance (resentencing before a different judge, with the promise kept) and allowing Santobello to withdraw his plea.",
 "Justice Douglas: the defendant's preference of remedy deserves considerable weight. Justice Marshall: the defendant should be allowed to withdraw the plea.",
 "<i>Benchimol</i> (1985): the government is bound only by what it actually promised. <i>Puckett v. United States</i> (2009): a breach claim not raised at sentencing is reviewed only for plain error. Problem D.1 asks what happened on remand (<i>People v. Santobello</i>, 1972)."])

B["benchimol"] = dict(name="<i>United States v. Benchimol</i>", basis="Written from the packet note (p. 128) and the Class 24 notes.", f=[
 "471 U.S. 453 (1985), U.S. Supreme Court. Per curiam opinion, issued without full briefing and argument.",
 "Benchimol pleaded guilty under an agreement in which the government would recommend probation. At sentencing, the prosecutor confirmed the recommendation in a single sentence (\"That is an accurate representation\") and said nothing more. The court sentenced him to six years.",
 "Benchimol moved to withdraw his plea. The district court denied relief. The Ninth Circuit reversed, holding that the government had breached by failing to state reasons or to make the recommendation enthusiastically.",
 "Does the government breach a plea agreement to recommend a sentence when it makes the recommendation without enthusiasm or explanation?",
 "Benchimol: a half-hearted recommendation is not the one he bargained for. Government: it did exactly what it promised.",
 "The government is bound by the terms it actually agreed to. Terms that were not part of the bargain cannot be implied.",
 "No breach. There was no claim or finding that the government had promised to recommend enthusiastically or to explain its reasons.",
 "Plea agreements are read like contracts. A party that wants enthusiasm or reasons must bargain for them expressly.",
 "Reversed.",
 "None. The sentence stood.",
 "Not covered in the packet note.",
 "Contrast <i>United States v. Davis</i> (3d Cir. 2024), Problem D.4: a prosecutor who recommends the minimum but then dwells on the harm to the victim may breach the agreement implicitly."])

B["maxwell"] = dict(name="<i>United States v. Maxwell</i>", basis="Written from the Class 24 notes, the agreement itself (packet pp. 170–176) and general knowledge of the Maxwell case.", f=[
 "118 F.4th 256 (2d Cir. 2024).",
 "In 2007 the U.S. Attorney's Office for the Southern District of Florida entered a non-prosecution agreement with Jeffrey Epstein. It stated that \"the United States\" would not charge any potential co-conspirators of Epstein. In 2020 the Southern District of New York indicted Ghislaine Maxwell for sex-trafficking offenses. She was convicted and sentenced to 20 years.",
 "The district court denied Maxwell's motion to dismiss based on the agreement. She appealed after conviction.",
 "Does a non-prosecution agreement made by one U.S. Attorney's Office bar a prosecution by another district?",
 "Maxwell: the agreement promised that \"the United States\" would not prosecute co-conspirators. Government: the agreement bound only the Florida office.",
 "A plea or non-prosecution agreement binds only the office that made it, unless the agreement affirmatively shows that a broader restriction was intended (the Second Circuit's <i>Annabi</i> rule).",
 "The agreement did not bind the Southern District of New York.",
 "Nothing in the text or the negotiation history showed an intent to bind other districts. Courts read these agreements as contracts. Allowing one office to bind the whole federal government without approval from the Justice Department in Washington would raise serious policy problems.",
 "Affirmed.",
 "None. The conviction stood.",
 "Not covered in class.",
 "The Supreme Court declined to review the case. Problem D.3 raises the same question of who is bound."])

B["ruiz"] = dict(name="<i>United States v. Ruiz</i>", basis="Written from the Class 24 notes and general knowledge of the case. The packet pages (pp. 130–131) are scanned.", f=[
 "536 U.S. 622 (2002), U.S. Supreme Court. Opinion by Justice Breyer, unanimous in the judgment. Justice Thomas concurred in the judgment.",
 "Agents found about 30 kilograms of marijuana in Ruiz's luggage at the border. Prosecutors offered a \"fast-track\" plea, with a reduced sentence, if she waived indictment, trial and appeal and also waived the right to impeachment information (evidence that would undercut government witnesses) and to information supporting affirmative defenses. She refused the waiver, pleaded guilty without an agreement, and received a longer sentence.",
 "The Ninth Circuit held that the Constitution requires disclosure of impeachment information before a plea, so the waiver condition was unlawful.",
 "Does the Constitution require the government to disclose impeachment information before a defendant pleads guilty?",
 "Ruiz: without the information, her plea could not be knowing and voluntary. Government: impeachment information matters to trial fairness, not to the validity of a plea.",
 "A plea is valid if knowing, intelligent and voluntary, even if the defendant does not know every circumstance. Impeachment information is special to the fairness of a trial.",
 "The Constitution does not require disclosure of impeachment information before a plea. The waiver of information supporting affirmative defenses was also upheld.",
 "Requiring disclosure would add little to the accuracy of pleas, could expose informants and ongoing investigations, and could disrupt plea bargaining. The government's offer already promised any information establishing factual innocence.",
 "Reversed.",
 "None. The sentence stood.",
 "Justice Thomas: <i>Brady</i> protects only a fair trial, so the Court did not need to weigh the benefits of disclosure.",
 "Courts are divided on whether exculpatory evidence of factual innocence must be disclosed before a plea. See <i>Alvarez</i> and Problems E.1–E.4."])

B["alvarez"] = dict(name="<i>Alvarez v. City of Brownsville</i>", basis="Written from general knowledge of the case. The packet pages are scanned, so check this against the packet, especially Judge Higginson's concurrence, which the packet assigns.", f=[
 "904 F.3d 382 (5th Cir. 2018) (en banc, meaning decided by the full court).",
 "George Alvarez, 17, was charged with assaulting a jail guard after a scuffle during booking. He pleaded guilty and was sentenced to eight years. Years later, a jail video surfaced in another lawsuit that showed he had not committed the assault, and the Texas Court of Criminal Appeals declared him actually innocent. He sued the city under 42 U.S.C. § 1983, the federal civil-rights statute.",
 "A jury found for Alvarez on his claim that withholding the video violated <i>Brady v. Maryland</i>. A panel of the Fifth Circuit affirmed. The full court reheard the case.",
 "Does the government violate <i>Brady v. Maryland</i> by withholding exculpatory evidence before a guilty plea?",
 "Alvarez: suppressing evidence of innocence makes a plea unknowing. City: <i>Brady</i> is a trial right, and <i>Ruiz</i> limits pre-plea disclosure.",
 "In the Fifth Circuit, the <i>Brady</i> disclosure right is a trial right. A defendant who pleads guilty cannot claim a <i>Brady</i> violation for evidence withheld before the plea.",
 "No constitutional violation. The judgment for Alvarez was reversed.",
 "The court followed its earlier precedent and read <i>Ruiz</i> as consistent with treating <i>Brady</i> as a trial right.",
 "Reversed and rendered (judgment entered for the city).",
 "None for Alvarez on the <i>Brady</i> claim.",
 "Judge Higginson concurred, and the packet assigns his opinion. Several judges dissented.",
 "The circuits remain divided on whether exculpatory evidence must be disclosed before a plea. Problem E.4 is based on these facts."])

B["padilla"] = dict(name="<i>Padilla v. Kentucky</i>", basis="Written from the Class 24 notes and general knowledge of the case. The packet pages (pp. 134–135) are scanned.", f=[
 "559 U.S. 356 (2010), U.S. Supreme Court. Opinion by Justice Stevens. Justice Alito, joined by Chief Justice Roberts, concurred in the judgment. Justice Scalia, joined by Justice Thomas, dissented.",
 "Padilla, a lawful permanent resident for over 40 years and a Vietnam veteran, was charged in Kentucky with transporting marijuana. His lawyer told him not to worry about deportation. He pleaded guilty to an offense that made deportation virtually automatic.",
 "The Kentucky Supreme Court denied post-conviction relief, holding that deportation is a collateral consequence outside the Sixth Amendment.",
 "Does the Sixth Amendment require defense counsel to advise a noncitizen client about the deportation consequences of a guilty plea?",
 "Padilla: wrong advice about the most important consequence of the plea is deficient performance. Kentucky: deportation is collateral and outside counsel's constitutional duty.",
 "Under <i>Strickland</i>, a defendant must show deficient performance and prejudice. Deportation is so closely tied to the criminal process that advice about it falls within the Sixth Amendment.",
 "Counsel must tell a client whether a plea carries a risk of deportation. When the consequence is clear, as here, counsel must say so. When it is unclear, counsel must advise that the charges may carry that risk.",
 "Deportation is a severe penalty and often matters more to the client than any prison term. The line between direct and collateral consequences does not fit deportation.",
 "Reversed and remanded.",
 "The case was sent back to decide prejudice: whether there is a reasonable probability Padilla would have rejected the plea and gone to trial.",
 "Justice Alito: counsel must not give wrong advice and should tell clients to consult an immigration lawyer, but need not explain immigration law. Justice Scalia: the Sixth Amendment covers only the criminal prosecution itself.",
 "<i>Chaidez v. United States</i> (2013): <i>Padilla</i> does not apply retroactively. <i>Lee v. United States</i> (2017): prejudice can be shown even when a trial was nearly hopeless, if deportation was the deciding issue."])

B["frye"] = dict(name="<i>Missouri v. Frye</i>", basis="Written from the Class 24 notes and general knowledge of the case. The packet pages (pp. 136–138) are scanned.", f=[
 "566 U.S. 134 (2012), U.S. Supreme Court. Opinion by Justice Kennedy, 5–4. Justice Scalia, joined by Chief Justice Roberts and Justices Thomas and Alito, dissented.",
 "Frye was charged with driving with a revoked license, a felony because of prior offenses. The prosecutor sent his lawyer a letter offering a misdemeanor plea with 90 days in jail, with a deadline. The lawyer never told Frye, and the offer expired. Frye was arrested again for the same offense, pleaded guilty without an agreement, and was sentenced to three years.",
 "The Missouri Court of Appeals found ineffective assistance and allowed Frye to withdraw his plea. The Supreme Court agreed to hear the case.",
 "Does defense counsel's failure to tell the client about a formal plea offer violate the Sixth Amendment?",
 "Frye: he lost a far better deal because of his lawyer's failure. Missouri: Frye later pleaded guilty knowingly, so he received a fair process.",
 "Defense counsel must communicate formal plea offers from the prosecution that may be favorable to the accused.",
 "Counsel's performance was deficient. To show prejudice, Frye had to show a reasonable probability that he would have accepted the offer, the prosecution would not have withdrawn it, and the court would have accepted it.",
 "Because nearly all convictions come from pleas, plea bargaining is a critical stage of the prosecution and the right to effective counsel applies to it. Frye's new arrest raised doubt about whether the prosecutor or the court would have let the deal stand.",
 "Vacated and remanded.",
 "The state court was to decide prejudice under the three-part test.",
 "Justice Scalia: the Constitution does not guarantee a plea bargain, and a defendant who later pleads guilty knowingly has received what the Constitution requires.",
 "Decided the same day as <i>Lafler v. Cooper</i>. Class 24 noted the open question whether counsel must start plea negotiations (Problem G.4)."])

B["lafler"] = dict(name="<i>Lafler v. Cooper</i>", basis=GK, f=[
 "566 U.S. 156 (2012), U.S. Supreme Court. Opinion by Justice Kennedy, 5–4. Justice Scalia, joined by Justice Thomas and in part by Chief Justice Roberts, dissented. Justice Alito dissented separately.",
 "Cooper shot at a woman in Michigan, hitting her in the buttock, hip and abdomen. The prosecution offered a plea with a sentence of 51 to 85 months. His lawyer told him the prosecution could not prove intent to murder because she had been shot below the waist. Cooper rejected the offer, was convicted at trial, and received 185 to 360 months.",
 "The state courts rejected his ineffective-assistance claim. A federal court granted habeas relief and ordered specific performance of the original offer, and the Sixth Circuit affirmed.",
 "When bad advice leads a defendant to reject a plea offer and he is then convicted at a fair trial, is he prejudiced, and what is the remedy?",
 "Cooper: but for the advice he would have taken a far shorter sentence. Michigan: a fair trial cures any error in plea bargaining.",
 "The defendant must show a reasonable probability that, but for counsel's error, he would have accepted the offer, the prosecution would not have withdrawn it, the court would have accepted it, and the resulting conviction or sentence would have been less severe.",
 "The deficient advice was conceded, and Cooper showed prejudice.",
 "The right to effective counsel applies to plea bargaining, and a later fair trial does not cure the loss of a better outcome.",
 "Vacated and remanded.",
 "The state must reoffer the plea. If Cooper accepts, the trial court may decide whether to vacate the conviction and resentence under the plea, or leave the trial result in place.",
 "Justice Scalia: the Court created a constitutional right to plea bargaining. Justice Alito: the remedy is unworkable.",
 "Problem G.1 tests the remedy when the original deal can no longer be restored."])

# ---------------- cards ----------------
# kind: case | note | other ; detail: list of brief keys or html
ITEMS = {
"courts": [
 dict(t="<i>Boykin v. Alabama</i>", m="U.S. · 1969", s="A judge may not accept a guilty plea unless the record shows the defendant entered it voluntarily and understood what he was giving up. A silent record is not enough.", src="Packet §A (scanned)", line=L_VALID, briefs=["boykin"]),
 dict(t="<i>North Carolina v. Alford</i>", m="U.S. · 1970", s="A judge may accept a guilty plea from a defendant who still says he is innocent, if the plea is voluntary and intelligent and the record strongly supports guilt.", src="Packet §A, pp. 103–104 · Class 21", line=L_VALID, briefs=["alford"]),
 dict(t="<i>In re Cross</i>", m="Assigned in §A", s=None, src="Packet §A (scanned)", line=L_VALID, briefs=[], missing="Not summarized. The packet pages are scanned and the case doesn't appear in the class notes."),
 dict(t="<i>United States v. Werker</i>", m="2d Cir. · 1976", s="A federal trial judge may not tell a defendant, before he pleads, what sentence he will receive. The judge must stay out of plea discussions entirely, except as Rule 11 provides.", src="Packet §A, pp. 107–109", line=L_VALID, briefs=["werker"]),
 dict(t="A Note on <i>Jackson</i> and <i>Brady</i>", m="U.S. · 1968, 1970", s="<i>Jackson</i>: reserving death for defendants who go to trial needlessly penalizes the jury right. <i>Brady</i>: a plea entered to avoid that same death penalty is still valid if voluntary and intelligent.", src="Packet §B, pp. 112–115 · Class 22", line=L_PRESS, briefs=["jackson","brady"]),
 dict(t="<i>North Carolina v. Pearce</i>", m="U.S. · 1969", s="A harsher sentence after a defendant wins a new trial is presumed vindictive unless the judge justifies it on the record.", src="Packet §B (scanned) · Class 22", line=L_PRESS, briefs=["pearce"]),
 dict(t="A Note on <i>Blackledge v. Perry</i>", m="U.S. · 1974", s="A prosecutor may not answer a defendant's request for a new trial by bringing a felony charge for the same conduct.", src="Packet §B (scanned) · Class 22", line=L_PRESS, briefs=["perry"]),
 dict(t="<i>Bordenkircher v. Hayes</i>", m="U.S. · 1978", s="A prosecutor may threaten a habitual-offender charge carrying life if the defendant refuses a plea, and then bring it. That is not punishment while the defendant is free to accept or reject the offer.", src="Packet §B (scanned) · Class 22", line=L_PRESS, briefs=["bordenkircher"]),
 dict(t="A Note on <i>Wasman</i> and <i>McCullough</i>", m="U.S. · 1984, 1986", s="A harsher sentence after retrial may rest on any new conduct or events. The <i>Pearce</i> presumption does not apply when the judge granted the new trial herself or different sentencers were involved.", src="Packet §B, p. 123", line=L_PRESS, briefs=["wasman","mccullough"]),
 dict(t="A Note on <i>United States v. Goodwin</i>", m="U.S. · 1982", s="No presumption of vindictiveness applies when a prosecutor adds a felony before trial after a jury demand. The defendant must prove actual vindictiveness.", src="Packet §B, p. 124", line=L_PRESS, briefs=["goodwin"]),
 dict(t="<i>Santobello v. New York</i>", m="U.S. · 1971", s="A broken prosecutorial promise that induced a plea entitles the defendant to relief, even if the judge was not influenced. The remedy is specific performance or withdrawal of the plea.", src="Packet §C, pp. 126–127 · Class 24", line=L_PROM, briefs=["santobello"]),
 dict(t="A Note on <i>United States v. Benchimol</i>", m="U.S. · 1985", s="Making the promised recommendation without enthusiasm or reasons is no breach. The government owes only what it promised.", src="Packet §C, p. 128 · Class 24", line=L_PROM, briefs=["benchimol"]),
 dict(t="<i>United States v. Maxwell</i>", m="2d Cir. · 2024 · not in the table of contents", s="A non-prosecution agreement made by one U.S. Attorney's Office did not bind another district. These agreements are read as contracts and bind only the office that made them unless they clearly say otherwise.", src="Packet pp. 170–176 · Class 24", line=L_PROM, briefs=["maxwell"]),
 dict(t="<i>United States v. Ruiz</i>", m="U.S. · 2002", s="The Constitution does not require the government to disclose impeachment information before a guilty plea.", src="Packet §D, pp. 130–131 · Class 24", line=L_DISC, briefs=["ruiz"]),
 dict(t="<i>Alvarez v. City of Brownsville</i>", m="5th Cir. (en banc) · 2018 · Higginson, J., concurring", s="The duty to disclose favorable evidence is a trial right, so withholding exculpatory evidence before a guilty plea did not violate it.", src="Packet §D (scanned)", line=L_DISC, briefs=["alvarez"]),
 dict(t="A Note on <i>Padilla v. Kentucky</i>", m="U.S. · 2010", s="Counsel performs deficiently by failing to tell a noncitizen client that a plea clearly carries deportation.", src="Packet §E, pp. 134–135 · Class 24", line=L_DISC, briefs=["padilla"]),
 dict(t="<i>Missouri v. Frye</i>", m="U.S. · 2012", s="Counsel must tell the client about formal plea offers. Prejudice requires showing that the defendant, the prosecution and the court would all have gone through with the deal.", src="Packet §E, pp. 136–138 · Class 24", line=L_DISC, briefs=["frye"]),
 dict(t="A Note on <i>Lafler v. Cooper</i>", m="U.S. · 2012", s="When bad advice leads a defendant to reject an offer and he receives more after trial, he is prejudiced. The remedy can be to require the prosecution to reoffer the deal.", src="Packet §E (scanned)", line=L_DISC, briefs=["lafler"]),
],
"books": [
 dict(t="Fed. R. Crim. P. 11", m="Pleas", s="Governs how federal courts take guilty pleas: personal questioning in open court, voluntariness, a factual basis, and no judicial participation in negotiations.", src="Supplement to §A · Classes 21 and 24", line=L_VALID, html="""
<h4>Key provisions</h4>
<dl class="brief-list">
<div><dt>11(a)</dt><dd>The kinds of plea: not guilty, guilty, and <i>nolo contendere</i> ("I do not contest"), which allows a conviction without an admission of guilt. A conditional plea, with the court's and government's consent, preserves a named pretrial issue (such as a denied suppression motion) for appeal.</dd></div>
<div><dt>11(b)(1)</dt><dd>The plea colloquy, meaning the judge's questioning of the defendant. The judge must personally tell the defendant about the trial rights given up (jury, confrontation, silence, presenting evidence, counsel), the charge and its elements, the maximum penalty and any mandatory minimum, forfeiture, restitution, the role of the Sentencing Guidelines, and any appeal waiver.</dd></div>
<div><dt>11(b)(2)</dt><dd>The judge must confirm the plea is voluntary and did not result from force, threats, or promises other than those in a plea agreement.</dd></div>
<div><dt>11(b)(3)</dt><dd>The judge must find a factual basis for the plea.</dd></div>
<div><dt>11(c)(1)</dt><dd>The court must not take part in plea discussions. An agreement may provide that the government will (A) not bring or will dismiss charges, (B) recommend a sentence, which does not bind the court, or (C) agree to a specific sentence, which binds the court once it accepts the agreement.</dd></div>
<div><dt>Practice</dt><dd>Under a type (B) agreement, the judge may calculate the Guidelines differently or reject the recommendation, and the defendant cannot withdraw the plea for that reason (Class 21).</dd></div>
</dl>"""),
 dict(t="Plea agreement, <i>United States v. Rahman</i>", m="E.D.N.Y. · 2022 · not in the table of contents", s="A full federal plea agreement, showing the standard terms in practice.", src="Packet pp. 159–168", line=L_VALID, html="""
<h4>Key terms</h4>
<dl class="brief-list">
<div><dt>Plea</dt><dd>Waiver of indictment and a guilty plea to one conspiracy count. The statutory maximums, restitution, forfeiture and special assessment are spelled out.</dd></div>
<div><dt>Guidelines</dt><dd>The Guidelines are advisory. The parties' estimate does not bind the court or the Probation Department, and a different calculation is no ground to withdraw the plea.</dd></div>
<div><dt>Waivers</dt><dd>No appeal or collateral attack (a later challenge such as a § 2255 motion) if the sentence is 60 months or less, except claims of ineffective assistance of counsel. Further waivers cover limitations and venue defenses if the plea is later vacated, and any additional disclosure from the government.</dd></div>
<div><dt>Government's promises</dt><dd>No further charges for the conduct described, dismissal of the indictment, and a recommendation of 18 to 24 months under Rule 11(c)(1)(B). The government is released from the recommendation if new information comes to light or the defendant breaches.</dd></div>
<div><dt>Collateral consequences</dt><dd>The defendant acknowledges automatic disbarment under New York law and possible immigration consequences, and agrees to plead regardless.</dd></div>
<div><dt>Package deal</dt><dd>The agreement depends on both co-defendants pleading. If either does not, the government may void the agreements and proceed to trial.</dd></div>
<div><dt>Scope</dt><dd>The agreement binds only this U.S. Attorney's Office (compare <i>Maxwell</i>).</dd></div>
</dl>"""),
],
"commentary": [
 dict(t="A Note on Early Cases", m="Professor's note", s="Nineteenth-century disapproval of plea bargaining, and <i>Shelton v. United States</i>, the source of the voluntariness standard later adopted in <i>Brady</i>.", src="Packet §B, p. 111", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>Nineteenth century</dt><dd>As plea bargaining took hold, many appellate courts condemned it. Michigan's high court held that no pressure at all may be used to make a defendant give up any right (<i>O'Hara v. People</i>, 1879). Professor Nancy King writes that many judges found the idea of bargaining away the jury right abhorrent.</dd></div>
<div><dt><i>Shelton</i>, panel (5th Cir. 1957)</dt><dd>Shelton pleaded guilty in exchange for dismissed charges and a one-year recommendation, then sought to vacate the plea as induced by promises. The panel ruled for him, 2–1. Judge Rives wrote that justice and liberty are not subjects for bargaining. Judge Tuttle dissented and proposed the voluntariness standard.</dd></div>
<div><dt><i>Shelton</i>, en banc</dt><dd>The full court reversed, 3–2, adopting Judge Tuttle's view: Shelton received exactly what he bargained for.</dd></div>
<div><dt><i>Shelton</i>, Supreme Court (1958)</dt><dd>The Court reversed in a two-sentence opinion, based on the Solicitor General's confession of error about the adequacy of the plea inquiry. It did not rule on whether plea bargaining is lawful.</dd></div>
<div><dt>Commentary</dt><dd>Professor Alschuler suggests that the confession of error let the Justice Department avoid a ruling that plea bargaining was unlawful.</dd></div>
<div><dt>Significance</dt><dd>The Supreme Court adopted Judge Tuttle's standard in <i>Brady v. United States</i> (1970).</dd></div>
</dl>"""),
 dict(t="Background to <i>Jackson</i>, <i>Pearce</i> and <i>Bordenkircher</i>", m="Briefs and Justice Powell's case file", s="Excerpts showing how the Court reached its answers, including Justice Powell's move from the majority to a dissent in <i>Bordenkircher</i>.", src="Packet pp. 141–151 (scanned) · Class 22", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>p. 141</dt><dd>The government warned in <i>Jackson</i> that a rule invalidating any procedure that might induce a defendant to give up a right would mean a judge could never accept a plea to a lesser offense.</dd></div>
<div><dt>p. 143</dt><dd>The Solicitor General's hypothetical: a defendant sentenced leniently as a first offender turns out, after retrial, to have a long violent record. The Court later allowed new information, not only new conduct, to justify a harsher sentence.</dd></div>
<div><dt>p. 144</dt><dd>In <i>Bordenkircher</i>, the prosecutor acknowledged that his purpose was to avoid the inconvenience and necessity of a trial.</dd></div>
<div><dt>pp. 145–151</dt><dd>Justice Powell's file:
<ul>
<li>The memo recommending review.</li>
<li>The vote to hear the case.</li>
<li>His law clerk's view that the prosecutor's conduct violated due process.</li>
<li>His argument notes, including Justice Stewart's remark that the very concept of plea bargaining is pressure.</li>
<li>His later decision to await the dissent, and then to write his own.</li>
</ul></dd></div>
</dl>"""),
 dict(t="Federal plea and trial rates, FY 2022", m="Statistics", s="District-by-district shares of guilty pleas and trials.", src="Packet p. 152 · Class 22", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>S.D.N.Y.</dt><dd>96.1% pleas, 3.9% trials.</dd></div>
<div><dt>E.D.N.Y.</dt><dd>95.8% pleas, 4.2% trials.</dd></div>
<div><dt>Vermont</dt><dd>134 of 135 cases ended in pleas.</dd></div>
<div><dt>Arizona</dt><dd>0.7% trials.</dd></div>
<div><dt>S.D. Cal.</dt><dd>About 1% trials, driven by immigration cases.</dd></div>
<div><dt>Class 22 context</dt><dd>Prosecutors' leverage (mandatory minimums and recidivist charges) and the cost of trials both push cases toward pleas.</dd></div>
</dl>"""),
 dict(t="Study of New York pleas after <i>Baldwin v. New York</i>", m="Empirical study", s="After the jury right was extended to more misdemeanors, plea rates rose and sentences fell.", src="Packet p. 155 · Class 22", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>The change</dt><dd><i>Baldwin v. New York</i> (1970) extended the jury right to misdemeanors punishable by more than six months.</dd></div>
<div><dt>Findings</dt><dd>The share of these cases resolved by plea rose from 72% to 83.4%. Sentences under 60 days rose from 25% to 41%.</dd></div>
<div><dt>Reading</dt><dd>The predicted flood of jury trials did not come. Instead, prosecutors offered more to induce pleas, so a new trial right changed what pleas were worth.</dd></div>
</dl>"""),
],
"lectures": [
 dict(t="Class 21: Rule 11 and <i>Alford</i> pleas", m="Nov 18, 2026 · second half", s="How federal pleas are taken, <i>Alford</i> pleas, and \"fictional\" pleas to offenses with no factual basis.", src="Class notes 261118", line=L_VALID, html="""
<h4>Key points</h4>
<ul>
<li>Pleas, not trials, are where most criminal cases are decided.</li>
<li>Nolo contendere permits conviction without an admission. Federal prosecutors generally resist it. A conditional plea preserves a named pretrial issue for appeal.</li>
<li>The Rule 11 colloquy covers rights, consequences, voluntariness and factual basis. A court's different Guidelines calculation is no ground to withdraw the plea.</li>
<li>An <i>Alford</i> plea is still a conviction, with all its consequences. Maintaining innocence can also hurt the defendant before a parole board.</li>
<li>A fictional plea, such as a plea to inhaling toxic fumes to avoid deportation, differs from <i>Alford</i>. In <i>Alford</i> the evidence supported the pleaded offense. <i>Batchelder</i>'s charging discretion covers only charges the facts support.</li>
</ul>
<h4>Cases</h4><p><i>Alford</i> · <i>Batchelder</i></p>"""),
 dict(t="Class 22: Is plea bargaining constitutional?", m="Nov 23, 2026", s="From <i>Jackson</i> to <i>Bordenkircher</i>, the vindictiveness cases, bargaining about the odds, and the decline of trials.", src="Class notes 261123", line=L_PRESS, html="""
<h4>Key points</h4>
<ul>
<li><i>Jackson</i> treated "voluntary" as free from coercion. <i>Brady</i> treated it as knowing and intelligent, even under pressure. Together they leave plea bargaining largely immune from challenge.</li>
<li><i>Pearce</i> and <i>Perry</i> forbid penalizing a defendant for exercising a right. <i>Bordenkircher</i> holds that the give and take of plea bargaining is not such a penalty.</li>
<li>Neither dissent's rule would work. Under Blackmun's rule, prosecutors would charge the habitual count up front and offer to drop it. Under Powell's, they would stop stating their reasons.</li>
<li>Bargaining about the odds: an offer that tracks the likely outcome (7 years on a 10-year maximum with a 70% chance of conviction) is defensible. An offer set low only to deter trials penalizes the trial right, but a court cannot tell the two apart.</li>
<li>Charge bargaining and sentence bargaining are both coercive in the same way.</li>
<li>Offers involving third parties, such as dropping charges against a relative, are permitted in every circuit. <i>Bordenkircher</i>'s footnote 8 reserved the question.</li>
<li><i>Pearce</i> has moved from "new conduct" to "new information" (<i>Wasman</i>).</li>
<li>Trials are declining because of prosecutors' leverage (mandatory minimums, recidivist charges) and the cost of trials.</li>
</ul>
<h4>Cases</h4><p><i>Jackson</i> · <i>Brady</i> · <i>Pearce</i> · <i>Perry</i> · <i>Bordenkircher</i> · <i>Wasman</i></p>"""),
 dict(t="Class 24: The judge's role, broken promises, disclosure, counsel", m="Nov 30, 2026", s="Judicial participation, enforcing plea promises, pre-plea disclosure, and ineffective assistance in plea bargaining.", src="Class notes 261130", line=L_PROM, html="""
<h4>Key points</h4>
<ul>
<li>Rule 11(c)(1) keeps federal judges out of plea talks. Many states, including New York, let judges take part. That gives the defense information, but it can be coercive.</li>
<li>Plea agreements are read as contracts. After a breach under <i>Santobello</i>, courts usually order specific performance, because retrying an old case is hard. <i>Benchimol</i>: the government owes only what it promised.</li>
<li>A promise binds the office that made it. One U.S. Attorney's Office does not bind other districts without clear terms and approval from the Justice Department in Washington (<i>Maxwell</i>).</li>
<li><i>Ruiz</i> covers impeachment material only. Courts are divided on whether evidence of factual innocence must be disclosed before a plea.</li>
<li>The right to effective counsel applies to plea bargaining (<i>Padilla</i>, <i>Frye</i>). Putting on the record that an offer was made and communicated prevents later disputes. Whether counsel must start negotiations is unsettled.</li>
</ul>
<h4>Cases</h4><p><i>Santobello</i> · <i>Benchimol</i> · <i>Maxwell</i> · <i>Ruiz</i> · <i>Padilla</i> · <i>Frye</i></p>"""),
],
"problems": [
 dict(t="A. Introduction", m="5 problems · pp. 178–179", s="Bargaining about the odds, nonexistent and fictional crimes, and the Rule 11 factual basis.", src="Packet pp. 178–179", line=L_VALID, html="""
<dl class="brief-list">
<div><dt>A.1</dt><dd>Robbery and burglary, with three versions of the evidence: a shaky eyewitness, a suppressed confession, and seized goods with a 60% chance of surviving a suppression motion. What plea would each side offer or accept?<span class="iss">Issue: bargaining about the odds.</span></dd></div>
<div><dt>A.2</dt><dd>An ABA draft distinguishes giving a discount to some defendants who plead from punishing defendants who go to trial more than is justified. Is the distinction sound, and which system was in place in <i>Bordenkircher</i>?<span class="iss">Issue: discount versus penalty.</span></dd></div>
<div><dt>A.3</dt><dd>A plea to attempted second-degree manslaughter, a crime that cannot exist, because one cannot attempt a reckless killing.<span class="iss">Issue: whether a plea needs a real offense.</span></dd></div>
<div><dt>A.4</dt><dd><i>United States v. Monzon</i> (9th Cir. 2005): during the colloquy the defendant denies possessing the gun to protect the drugs, and no one objects.<span class="iss">Issue: Rule 11 factual basis, raised for the first time on appeal.</span></dd></div>
<div><dt>A.5</dt><dd>A noncitizen pleads to "inhaling toxic fumes" in place of marijuana possession to avoid deportation.<span class="iss">Issue: fictional pleas.</span><span class="cls">Discussed in Class 21: unlike <i>Alford</i>, no facts support the offense.</span></dd></div>
</dl>"""),
 dict(t="B. Permissible inducements", m="5 scenarios · pp. 179–180", s="Which plea inducements may a prosecutor constitutionally offer?", src="Packet pp. 179–180", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>(i)</dt><dd>Bringing additional charges, known all along, after the defendant wins an appeal.<span class="cls">Class 22: not permitted (<i>Pearce</i>, <i>Perry</i>).</span></dd></div>
<div><dt>(ii)</dt><dd>Dropping charges against the defendant's mother in exchange for his plea (<i>United States v. Nuckols</i>, 5th Cir. 1979).<span class="cls">Class 22: permitted (<i>Bordenkircher</i>'s footnote 8; <i>Brady</i>).</span></dd></div>
<div><dt>(iii)</dt><dd>Recommending leniency if the defendant drops a possibly meritorious speedy-trial motion.<span class="cls">Class 22: permitted. If the trial right can be bargained over, so can a motion.</span></dd></div>
<div><dt>(iv)</dt><dd>A lesser plea in exchange for giving up an appeal of a denied suppression motion (<i>People v. Esajerie</i>, N.Y. 1974).</dd></div>
<div><dt>(v)</dt><dd>Dismissing RICO forfeiture counts if the company pleads to securities fraud, cuts ties with an allegedly corrupt trader, and withholds his bonus.</dd></div>
</dl>"""),
 dict(t="C. Judicial role", m="1 problem · p. 180", s="A judge urges a plea mid-trial and then imposes a long sentence after conviction.", src="Packet p. 180", line=L_VALID, html="""
<dl class="brief-list">
<div><dt>C.1</dt><dd><i>Longval v. Meachum</i> (1st Cir. 1982): near the close of the prosecution's case, the judge urges a plea and warns of a substantial sentence if the jury convicts. The defendant goes on and is sentenced to 30 to 40 years. A co-defendant with a shorter record who pleaded received 3 years.<span class="iss">Issue: whether the sentence was vindictive, and the limits on judicial participation (compare <i>Werker</i>).</span></dd></div>
</dl>"""),
 dict(t="D. Broken promises", m="4 problems · p. 180", s="Remedies for breach, unenforceable promises, who is bound, and implicit breach.", src="Packet p. 180", line=L_PROM, html="""
<dl class="brief-list">
<div><dt>D.1</dt><dd>After winning in the Supreme Court, may Santobello choose to withdraw his plea rather than receive specific performance (<i>People v. Santobello</i>, 1972)?<span class="iss">Issue: who chooses the remedy.</span></dd></div>
<div><dt>D.2</dt><dd>A parent who kidnapped his daughter offers to return her in exchange for immunity, and the prosecutor "agrees."<span class="iss">Issue: whether the promise can be enforced.</span></dd></div>
<div><dt>D.3</dt><dd>An Eastern District of Virginia agreement not to prosecute other violations, followed by a South Carolina indictment arising from the same offenses.<span class="iss">Issue: who is bound by the promise (compare <i>Maxwell</i>).</span></dd></div>
<div><dt>D.4</dt><dd><i>United States v. Davis</i> (3d Cir. 2024): the government recommends the minimum sentence, then speaks at length about the victim's ordeal.<span class="iss">Issue: implicit breach under <i>Santobello</i> (contrast <i>Benchimol</i>).</span></dd></div>
</dl>"""),
 dict(t="E. Plea bargaining and <i>Brady</i>", m="4 problems · p. 181", s="Withheld evidence before a plea: exculpatory evidence, a dead witness, impeachment evidence, and a later-found video.", src="Packet p. 181", line=L_DISC, html="""
<dl class="brief-list">
<div><dt>E.1</dt><dd><i>Miller v. Angliker</i> (2d Cir. 1988): police reports pointing to another suspect were withheld before a "guilty but insane" plea. Does a waiver of "exculpatory material" change the answer?<span class="cls">Class 24: material exculpatory evidence can support relief, a general waiver does not automatically cover it, and <i>Ruiz</i> is distinguishable.</span></dd></div>
<div><dt>E.2</dt><dd>The prosecutor did not disclose during plea talks that the victim had died.<span class="cls">Class 24: generally not a <i>Brady</i> violation, because it does not bear on guilt, but it raises a candor problem for the prosecutor.</span></dd></div>
<div><dt>E.3</dt><dd>The complainant made two prior false accusations, and the offer is a misdemeanor without sex-offender registration.<span class="iss">Issue: impeachment evidence under <i>Ruiz</i>.</span></dd></div>
<div><dt>E.4</dt><dd>An exculpatory jail video is found after the plea. These are the facts of <i>Alvarez</i>.<span class="iss">Issue: the reach of <i>Ruiz</i>.</span></dd></div>
</dl>"""),
 dict(t="F. <i>North Carolina v. Pearce</i>", m="pp. 181–182 (partly scanned)", s="A harsher sentence after retrial, following a lenient first sentence.", src="Packet pp. 181–182", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>F.1</dt><dd>An insider-trading defendant received probation and house arrest after a downward departure for his daughter's grave illness. The rest of the problem is on a scanned page.</dd></div>
</dl>"""),
 dict(t="G. Plea bargaining and ineffective assistance", m="p. 182 (partly scanned)", s="Withdrawn cooperation pleas and the failure to negotiate at all.", src="Packet p. 182", line=L_DISC, html="""
<dl class="brief-list">
<div><dt>G.1</dt><dd>On new counsel's advice, a defendant withdraws a cooperation plea (7 to 15 years) and receives 20 to 40 years after trial. The co-defendant he would have testified against is acquitted.<span class="cls">Class 24: even if counsel was ineffective, the remedy is hard because the deal depended on testimony that can no longer be given.</span></dd></div>
<div><dt>G.2–G.3</dt><dd>On scanned pages.</dd></div>
<div><dt>G.4</dt><dd>Counsel never sought a plea, and the defendant received 160 years while co-defendants received less than 40 (<i>Davis v. United States</i>, 2023, Jackson and Sotomayor, JJ., dissenting from the denial of certiorari).<span class="cls">Class 24: the Supreme Court has not decided whether counsel must start negotiations.</span></dd></div>
</dl>"""),
],
}

# keys and name variants for cross-references.
# "g" = matched anywhere on the page; "l" = short names matched only inside Unit 6 and its drawers.
REFS = {
 "<i>Boykin v. Alabama</i>": ("boykin", "Boykin v. Alabama|Boykin", ""),
 "<i>North Carolina v. Alford</i>": ("alford", "North Carolina v. Alford|Alford", ""),
 "<i>In re Cross</i>": ("cross", "In re Cross", ""),
 "<i>United States v. Werker</i>": ("werker", "United States v. Werker|Werker", ""),
 "A Note on <i>Jackson</i> and <i>Brady</i>": ("jackson-brady", "United States v. Jackson|Brady v. United States", "Jackson"),
 "<i>North Carolina v. Pearce</i>": ("pearce", "North Carolina v. Pearce|Pearce", ""),
 "A Note on <i>Blackledge v. Perry</i>": ("perry", "Blackledge v. Perry|Blackledge", "Perry"),
 "<i>Bordenkircher v. Hayes</i>": ("bordenkircher", "Bordenkircher v. Hayes|Bordenkircher", ""),
 "A Note on <i>Wasman</i> and <i>McCullough</i>": ("wasman-mccullough", "Wasman v. United States|Texas v. McCullough|Wasman|McCullough", ""),
 "A Note on <i>United States v. Goodwin</i>": ("goodwin", "United States v. Goodwin|Goodwin", ""),
 "<i>Santobello v. New York</i>": ("santobello", "Santobello v. New York|Santobello", ""),
 "A Note on <i>United States v. Benchimol</i>": ("benchimol", "United States v. Benchimol|Benchimol", ""),
 "<i>United States v. Maxwell</i>": ("maxwell", "United States v. Maxwell", "Maxwell"),
 "<i>United States v. Ruiz</i>": ("ruiz", "United States v. Ruiz|Ruiz", ""),
 "<i>Alvarez v. City of Brownsville</i>": ("alvarez", "Alvarez v. City of Brownsville", "Alvarez"),
 "A Note on <i>Padilla v. Kentucky</i>": ("padilla", "Padilla v. Kentucky|Padilla", ""),
 "<i>Missouri v. Frye</i>": ("frye", "Missouri v. Frye", "Frye"),
 "A Note on <i>Lafler v. Cooper</i>": ("lafler", "Lafler v. Cooper|Lafler", ""),
 "Fed. R. Crim. P. 11": ("rule11", "Fed. R. Crim. P. 11|Rule 11", ""),
 "Plea agreement, <i>United States v. Rahman</i>": ("rahman", "United States v. Rahman", "Rahman"),
 "A Note on Early Cases": ("early-cases", "Shelton v. United States", "Shelton"),
 "Background to <i>Jackson</i>, <i>Pearce</i> and <i>Bordenkircher</i>": ("powell-file", "", ""),
 "Federal plea and trial rates, FY 2022": ("plea-rates", "", ""),
 "Study of New York pleas after <i>Baldwin v. New York</i>": ("baldwin-study", "", ""),
}

# ---------------- OCR pass (2026-12-10): corrections from the packet text ----------------
def P(pages, extra=""):
    return f"Written from the packet text ({pages}){extra}."
B["cross"] = dict(name="<i>In re Personal Restraint of Cross</i>", basis=P("pp. 105–106", ", which reproduces only the part of the opinion on <i>Alford</i> pleas"), f=[
 "178 Wash. 2d 519 (2013), Supreme Court of Washington, sitting en banc (the full court). Opinion by Justice Chambers.",
 "Dayva Cross killed his wife and two of her three daughters in 2001. He entered an <i>Alford</i> plea, conceding that the evidence was sufficient to convict without admitting guilt, and was sentenced to death. The Washington Supreme Court affirmed the sentence on direct review in 2006.",
 "Cross then filed a personal restraint petition, Washington's procedure for challenging a conviction after direct appeal.",
 "May a court accept an <i>Alford</i> plea to a capital charge?",
 "Cross: at common law a defendant could not plead no contest to a capital charge, an <i>Alford</i> plea is in substance a no-contest plea, so the judge should not have accepted it. The State: an <i>Alford</i> plea requires findings that a common-law no-contest plea did not.",
 "Under Washington's rule CrR 4.2(d), a court may accept a guilty plea only if it is made voluntarily, competently and with an understanding of the charge and its consequences, and may enter judgment only if there is a factual basis for the plea. The evidence must be enough for a jury to find guilt.",
 "The common-law bar on no-contest pleas in capital cases does not apply to <i>Alford</i> pleas.",
 "Common-law courts refused implied admissions in capital cases because nothing tested whether the evidence proved guilt. An <i>Alford</i> plea is different: the judge must find a factual basis sufficient for a jury to convict and must find the plea knowing, voluntary and intelligent. The reason for the old rule therefore does not apply.",
 "Cross's challenge to the plea was rejected. (The packet excerpt covers only this issue.)",
 "None.",
 "Not reproduced in the packet.",
 "In 2018 the Washington Supreme Court held the state's death penalty unconstitutional as administered (<i>State v. Gregory</i>), and death sentences were converted to life imprisonment."])

B["boykin"]["basis"] = P("pp. 101–102", ", with procedural details from general knowledge")
B["alford"]["basis"] = P("pp. 103–104") + " Class 21 also covered it."
B["pearce"]["basis"] = P("pp. 116–118") + " Class 22 also covered it."
B["pearce"]["f"][10] = "Justice Black concurred in part and dissented in part: the record requirement is a rule the Court made up without constitutional basis. Justice White concurred in part: any objective information, not only the defendant's later conduct, should justify a harsher sentence. Justice Harlan concurred in part and dissented in part (omitted from the packet)."
B["perry"]["basis"] = P("the note on p. 119", ", with procedural details from general knowledge")
B["perry"]["f"][1] = "Perry was convicted in North Carolina's lowest trial court of misdemeanor assault with a deadly weapon. Under the state's two-tier system, his appeal entitled him to a trial de novo (a completely new trial) in a higher court. While the appeal was pending, the prosecutor obtained a felony indictment for the same conduct: assault with a deadly weapon with intent to inflict serious bodily injury. Perry pleaded guilty to it."
B["perry"]["f"][7] = "<i>Pearce</i> did not depend on proof of actual retaliation. A defendant must be free of the fear that the state will retaliate by substituting a more serious charge. There was no evidence of bad faith here, but the potential for vindictiveness was enough."
B["bordenkircher"]["basis"] = P("pp. 120–122") + " Class 22 also covered it."
B["santobello"]["basis"] = P("pp. 126–127") + " Class 24 also covered it."
B["ruiz"]["basis"] = P("pp. 130–131") + " Class 24 also covered it."
B["padilla"]["basis"] = P("the note on pp. 134–135", ", which quotes the majority, Justice Alito's concurrence and Justice Scalia's dissent")
B["frye"]["basis"] = P("pp. 136–138") + " Class 24 also covered it."
B["lafler"]["basis"] = P("the note on p. 139", ", with facts from general knowledge")
B["lafler"]["f"][6] = "The deficient advice was conceded, and Cooper showed prejudice: his minimum sentence was three and a half times what he would have received under the plea."
B["lafler"]["f"][7] = "A fair trial does not wipe clean counsel's deficient performance during plea bargaining, because criminal justice today is for the most part a system of pleas, not trials. The Court also discussed remedy problems: new information after the offer, whether the judge would have accepted the deal, and the resources already spent on trial."
B["lafler"]["f"][10] = "The four <i>Frye</i> dissenters dissented again. Justice Scalia: the Court's uncertainty about the remedy reflects a sense that there is no real constitutional violation, because the defendant was fairly tried, lawfully convicted and properly sentenced."
B["alvarez"]["basis"] = "The packet (p. 132) reproduces only Judge Higginson's concurrence, summarized under Separate opinions. The rest of the brief is written from general knowledge of the case, so check it."
B["alvarez"]["f"][10] = "Judge Higginson, concurring (the assigned excerpt): he agrees that <i>Brady</i> should not be turned from a fair-trial right into a pre-plea right. Any new rule would have to answer three questions. <b>Who</b> must disclose: whether police knowledge is imputed to the prosecutor before a plea, which may lead prosecutors to withhold offers or demand waivers. <b>What</b>: in effect \"<i>Brady</i> minus <i>Ruiz</i>,\" reviving the hard line between exculpatory and impeachment evidence. <b>When</b>: prosecutors would need to review the evidence first, which could mean more pretrial detention and superseding charges. He points to existing protections against innocent pleas: the ban on knowingly using false evidence (<i>Napue</i>, <i>Giglio</i>), the right to effective counsel, the <i>Boykin</i> colloquy, and Rule 11's factual-basis requirement. Several judges dissented."

def item(group, title):
    return next(i for i in ITEMS[group] if i["t"] == title)
item("courts", "<i>Boykin v. Alabama</i>")["src"] = "Packet §A, pp. 101–102"
item("courts", "<i>North Carolina v. Alford</i>")["src"] = "Packet §A, pp. 103–104 · Class 21"
c = item("courts", "<i>In re Cross</i>")
c.update(m="Wash. · 2013", s="The common-law bar on no-contest pleas to capital charges does not apply to <i>Alford</i> pleas, because a judge must first find the plea voluntary and supported by facts sufficient to convict.", src="Packet §A, pp. 105–106", briefs=["cross"])
c.pop("missing", None)
item("courts", "<i>North Carolina v. Pearce</i>")["src"] = "Packet §B, pp. 116–118 · Class 22"
item("courts", "A Note on <i>Blackledge v. Perry</i>")["src"] = "Packet §B, p. 119 · Class 22"
item("courts", "<i>Bordenkircher v. Hayes</i>")["src"] = "Packet §B, pp. 120–122 · Class 22"
a = item("courts", "<i>Alvarez v. City of Brownsville</i>")
a.update(m="5th Cir. (en banc) · 2018 · excerpt: Higginson, J., concurring", s="Judge Higginson agrees that the duty to disclose favorable evidence should not be extended to the plea stage. He sets out the questions any pre-plea rule would have to answer: who must disclose, what, and when.", src="Packet §D, p. 132")
item("courts", "A Note on <i>Lafler v. Cooper</i>")["src"] = "Packet §E, p. 139"
ITEMS["courts"] = [i for i in ITEMS["courts"] if i["t"] != "<i>United States v. Maxwell</i>"]

rule11, rahman = ITEMS["books"]
ITEMS["books"] = [rule11,
 dict(t="U.S. Attorneys' Manual on <i>Alford</i> pleas", m="DOJ policy", s="Federal prosecutors should avoid <i>Alford</i> pleas except in the most unusual circumstances, even though they are constitutional.", src="Packet p. 140", line=L_VALID, html="""
<dl class="brief-list">
<div><dt>Policy</dt><dd><i>Alford</i> pleas should be avoided except in the most unusual circumstances, even if no plea agreement is involved and the plea would cover all pending charges.</dd></div>
<div><dt>Reason</dt><dd>Prosecutors' involvement in inducing guilty pleas from defendants who protest their innocence may create an appearance of prosecutorial overreaching.</dd></div>
<div><dt>Contrast</dt><dd><i>Alford</i> holds such pleas constitutional, and <i>In re Cross</i> allows them even in capital cases. The federal limit is a matter of executive policy, not law.</dd></div>
</dl>"""),
 dict(t="Ariz. R. Crim. P. 17.4", m="State plea rule · 2023", s="Unlike Rule 11, Arizona lets judges take part in plea discussions with the parties' consent, or sends the discussions to a different judge.", src="Packet p. 142", line=L_VALID, html="""
<dl class="brief-list">
<div><dt>17.4(a)</dt><dd>The parties may negotiate any aspect of a case. A court may order counsel with settlement authority to take part in good-faith settlement discussions. The trial judge may take part only if the parties consent; otherwise another judge handles the discussion, and the case returns to the trial judge if no agreement is reached.</dd></div>
<div><dt>17.4(b)–(c)</dt><dd>The agreement must be written and signed. Before accepting it, the court must confirm that the defendant understands and agrees to all its terms.</dd></div>
<div><dt>17.4(d)–(e)</dt><dd>The court may reject sentencing terms after reviewing a presentence report. If it rejects the agreement or any term, the defendant may withdraw the plea.</dd></div>
<div><dt>17.4(v)</dt><dd>Victims may confer with the prosecutor before any resolution and must be heard before the court accepts or rejects the agreement.</dd></div>
<div><dt>Compare</dt><dd>Fed. R. Crim. P. 11(c)(1) bars any judicial participation (<i>Werker</i>).</dd></div>
</dl>"""),
 rahman,
 dict(t="Plea-agreement waivers of disclosure", m="E.D.N.Y. and S.D.N.Y. forms", s="Standard federal clauses in which the defendant gives up any claim based on undisclosed <i>Brady</i>, <i>Giglio</i> or Jencks Act material, except information establishing factual innocence.", src="Packet p. 169", line=L_DISC, html="""
<dl class="brief-list">
<div><dt>Waiver</dt><dd>By pleading guilty, the defendant waives any right to withdraw the plea or attack the conviction on the ground that the government failed to produce discovery, Jencks Act material, <i>Brady v. Maryland</i> material, or <i>Giglio</i> impeachment material not already produced.</dd></div>
<div><dt>Exception</dt><dd>Information establishing the defendant's factual innocence is carved out.</dd></div>
<div><dt>S.D.N.Y. version</dt><dd>Adds an acknowledgment that the defendant is pleading guilty because he is in fact guilty.</dd></div>
<div><dt>Why it matters</dt><dd>The carve-out tracks the question <i>Ruiz</i> left open: impeachment material may be waived, but whether evidence of innocence must be disclosed before a plea is unsettled. See Problems E.1–E.4.</dd></div>
</dl>"""),
 dict(t="Epstein non-prosecution agreement", m="S.D. Fla. · 2007", s="The federal agreement that deferred Jeffrey Epstein's prosecution to Florida and promised that \"the United States\" would not charge his potential co-conspirators.", src="Packet pp. 170–176 · Class 24", line=L_PROM, html="""
<h4>Key terms</h4>
<dl class="brief-list">
<div><dt>Deferral</dt><dd>Federal prosecution in the Southern District of Florida is deferred in favor of prosecution by the State of Florida, as long as Epstein meets the agreement's conditions.</dd></div>
<div><dt>State pleas</dt><dd>Epstein pleads guilty (not nolo contendere) to state solicitation charges, including one requiring sex-offender registration, and makes a binding recommendation of an 18-month county jail term plus community control.</dd></div>
<div><dt>Victims</dt><dd>Victims identified by the United States may sue under 18 U.S.C. § 2255. Epstein will not contest jurisdiction or liability, up to agreed damages.</dd></div>
<div><dt>Co-conspirators</dt><dd>If Epstein fulfills the agreement, "the United States also agrees that it will not institute any criminal charges against any potential co-conspirators of Epstein," naming four individuals. The federal grand jury investigation is suspended.</dd></div>
<div><dt>Breach</dt><dd>If the U.S. Attorney finds a willful violation, the United States may terminate the agreement and prosecute.</dd></div>
</dl>
"""),
 dict(t="State laws requiring immigration warnings", m="Cited in <i>Padilla</i>", s="A list of states that require judges to warn defendants of possible immigration consequences before accepting a guilty plea.", src="Packet p. 177", line=L_DISC, html="""
<dl class="brief-list">
<div><dt>Rule</dt><dd>Many states, including New York (CPL § 220.50(7)), California, Florida and Texas, require the trial judge to advise defendants of possible immigration consequences before accepting a guilty plea.</dd></div>
<div><dt>Standards</dt><dd>The ABA Standards recommend a duty for defense counsel to fully advise of deportation consequences (§ 14-3.2) and a parallel duty for the court (§ 19-2.3).</dd></div>
<div><dt>Why it matters</dt><dd><i>Padilla</i> relied on these sources to show that advice about deportation is part of the prevailing professional norms for defense counsel.</dd></div>
</dl>"""),
]
# The Epstein drawer also carries the Maxwell brief (how the agreement was litigated).
EPSTEIN_EXTRA = "maxwell"

com = ITEMS["commentary"]
bg = item("commentary", "Background to <i>Jackson</i>, <i>Pearce</i> and <i>Bordenkircher</i>")
bg.update(m="Briefs, news, trial transcript and Justice Powell's case file", src="Packet pp. 141–151 · Class 22", s="Source documents behind the cases: the government's <i>Jackson</i> brief, the Solicitor General's <i>Pearce</i> hypothetical, Hayes's testimony about \"cop-out court,\" and Justice Powell's <i>Bordenkircher</i> file.", html="""
<dl class="brief-list">
<div><dt>p. 141: <i>Jackson</i> brief</dt><dd>The government warned that the district court's principle (any procedure mitigating punishment is invalid if it might induce a defendant to give up a right) would bar pleas to lesser offenses, rob the process of flexibility, and lead to heavier penalties.</dd></div>
<div><dt>p. 143: Solicitor General and <i>McCullough</i></dt><dd>The SG's hypothetical: a supposed first offender, after retrial, turns out to have a long violent record. Nothing in <i>Pearce</i> should require the same sentence. Also a 1980 newspaper report that the Texas prosecutor joined McCullough's new-trial motion, partly because a retrial could bring a harsher sentence.</dd></div>
<div><dt>p. 144: Hayes's testimony</dt><dd>Hayes described "cop-out court": the prosecutor offered five years and said that if he refused, he would be indicted as a habitual offender. Hayes said he would "take my odds with the jury." The prosecutor confirmed that his aim was to save the court the inconvenience and necessity of a trial.</dd></div>
<div><dt>pp. 145–151: Justice Powell's file</dt><dd>Handwritten and partly illegible in the scan. It includes the preliminary memo (the Sixth Circuit applied <i>Pearce</i> and <i>Perry</i>), the votes to grant review, a law clerk's memo proposing a narrow ruling for Hayes, Powell's notes that the life sentence was "terribly harsh" but not clearly coercion, and the circulation of opinions.</dd></div>
</dl>""")
rates = item("commentary", "Federal plea and trial rates, FY 2022")
rates["m"] = "Statistics · Table 11"; rates["src"] = "Packet pp. 152–154 · Class 22"
bal = item("commentary", "Study of New York pleas after <i>Baldwin v. New York</i>")
bal.update(src="Packet pp. 155–156 · Class 22", s="After the jury right was extended to more misdemeanors, plea rates rose and sentences fell. A 2016–2022 table of New York City minor-offense outcomes shows trials have nearly vanished.", html="""
<dl class="brief-list">
<div><dt>The change</dt><dd><i>Baldwin v. New York</i> (1970) extended the jury right to misdemeanors punishable by more than six months.</dd></div>
<div><dt>Before (Jan.–June 1970)</dt><dd>5,927 cases, 3,594 not dismissed. Of those, 72.3% pleaded guilty, 15.2% were convicted by a judge, and 12.4% were acquitted.</dd></div>
<div><dt>After (July–Dec. 1970)</dt><dd>4,196 cases, 2,489 not dismissed. Of those, 83.4% pleaded guilty. A judge convicted 5.8% and acquitted 8%. A jury convicted 0.5% and acquitted 2%.</dd></div>
<div><dt>Sentences</dt><dd>Sentences under 60 days rose from 25% to 41%. Sentences over 60 months fell from 17% to 9%.</dd></div>
<div><dt>New York today (p. 156)</dt><dd>In 2023, New York Criminal Court had 102,490 dispositions. Only 106 (0.1%) were resolved by trial, and 56 of those were acquittals.</dd></div>
<div><dt>Reading</dt><dd>The predicted flood of jury trials did not come. Prosecutors offered more to induce pleas (Columbia Journal of Law and Social Problems, 1971).</dd></div>
</dl>""")
com.append(dict(t="A Note on Federal Drug Sentencing", m="Professor's note", s="How prosecutors use recidivist informations under 21 U.S.C. § 851 to raise mandatory minimums, illustrated by a defendant who refused a plea and received life.", src="Packet p. 157", line=L_PRESS, html="""
<dl class="brief-list">
<div><dt>The statute</dt><dd>Selling 5 kilograms of cocaine carries a mandatory 10 years to life (21 U.S.C. § 841). If the prosecutor files an information under § 851 listing one prior felony drug conviction, the minimum doubles to 20 years. With two priors, the sentence is mandatory life.</dd></div>
<div><dt><i>Paladin</i> (D.N.H.)</dt><dd>A mid-level dealer with two prior state drug convictions was told during plea talks that the prosecutor would file both priors if he did not plead. He refused, the information was filed, and after conviction he received mandatory life.</dd></div>
<div><dt>The judge</dt><dd>Judge Barbadoro called the life sentence excessive but lawful and all but invited the government to withdraw the information. The prosecutor refused, saying Paladin had been given many chances to admit guilt to a lesser charge.</dd></div>
<div><dt>Connection</dt><dd>This is <i>Bordenkircher</i> leverage built into federal law, and an example of the prosecutorial leverage discussed in Class 22.</dd></div>
</dl>"""))
com.append(dict(t="Letter to Judge Engelmayer on superseding indictments", m="S.D.N.Y. · 2018", s=None, missing="The scan is mostly illegible. It is a government letter about seeking a superseding indictment, a new indictment that replaces the old one, against one defendant in a multi-defendant case.", src="Packet p. 158 (poor scan)", line=L_PRESS, html="""<p class="dbasis">The scan is mostly illegible even after OCR. The readable portion shows the government telling the court it intends to seek a superseding indictment against one defendant, without new charges against the co-defendants. That makes it an example of the charging leverage discussed in <i>Bordenkircher</i> and <i>Goodwin</i>.</p>"""))

prob = ITEMS["problems"]
f = item("problems", "F. <i>North Carolina v. Pearce</i>")
f.update(m="3 problems · pp. 181–182", s="Harsher sentences after retrial: new circumstances, added enhancements, and a sentence after a withdrawn plea.", src="Packet pp. 181–182", html="""
<dl class="brief-list">
<div><dt>F.1</dt><dd>An insider trader received probation and house arrest after a departure for his gravely ill daughter. His conviction was reversed, he was retried and convicted, and by resentencing his daughter had died. Can the court impose 21 months?<span class="iss">Issue: whether new circumstances that remove the reason for leniency justify a harsher sentence (<i>Wasman</i>).</span></dd></div>
<div><dt>F.2</dt><dd><i>Hood v. State</i> (Tex. Crim. App. 2006): after reversal, the prosecutor reindicts with two enhancements that were omitted by mistake, and the sentence rises from 20 years to life.<span class="iss">Issue: vindictiveness when the court credits the prosecutor's explanation (<i>Perry</i>, <i>Goodwin</i>).</span></dd></div>
<div><dt>F.3</dt><dd>A defendant pleads guilty for five years, withdraws the plea, and is convicted at trial. The same judge imposes ten years.<span class="iss">Issue: whether <i>Pearce</i> applies to a sentence after a withdrawn plea (see <i>Alabama v. Smith</i>, 1989).</span></dd></div>
</dl>""")
g = item("problems", "G. Plea bargaining and ineffective assistance")
g.update(m="4 problems · pp. 182–183", s="Remedies for lost plea offers, the uncommunicated offer, and the failure to negotiate at all.", src="Packet pp. 182–183", html="""
<dl class="brief-list">
<div><dt>G.1</dt><dd>On new counsel's advice, given without reviewing the evidence, a defendant withdraws a cooperation plea (7 to 15 years) and receives 20 to 40 years after trial. The co-defendant he would have testified against is acquitted.<span class="cls">Class 24: even assuming ineffective assistance, the remedy is hard because the deal depended on testimony that can no longer be given.</span></dd></div>
<div><dt>G.2</dt><dd>Counsel fails to convey a five-year offer. Before trial, new witnesses show the defendant was second in command of the conspiracy, and he receives 15 years. He wins a <i>Frye</i> claim. What remedy?<span class="iss">Issue: <i>Lafler</i> remedies when new information emerges after the offer (Turner, 48 Wake Forest L. Rev. 949).</span></dd></div>
<div><dt>G.3</dt><dd>A felony DWI defendant's counsel never conveys a misdemeanor offer of 30 days. Ten days later the defendant is arrested again, the offer expires, and he pleads to the felony and receives two years.<span class="iss">Issue: <i>Frye</i> prejudice when a new arrest might have led the prosecutor or court to withdraw the deal. These are close to <i>Frye</i>'s own facts.</span></dd></div>
<div><dt>G.4</dt><dd>Counsel never sought a plea, and the defendant received 160 years while co-defendants received less than 40 (<i>Davis v. United States</i>, 2023, Jackson and Sotomayor, JJ., dissenting from the denial of certiorari).<span class="cls">Class 24: the Supreme Court has not decided whether counsel must start negotiations.</span></dd></div>
</dl>""")

REFS.pop("<i>United States v. Maxwell</i>", None)
REFS.update({
 "<i>In re Cross</i>": ("cross", "In re Cross|In re Personal Restraint of Cross", "Cross"),
 "Epstein non-prosecution agreement": ("epstein-npa", "United States v. Maxwell|Epstein non-prosecution agreement", "Maxwell"),
 "U.S. Attorneys' Manual on <i>Alford</i> pleas": ("usam-alford", "", ""),
 "Ariz. R. Crim. P. 17.4": ("ariz-17-4", "", ""),
 "Plea-agreement waivers of disclosure": ("brady-waivers", "", ""),
 "State laws requiring immigration warnings": ("immigration-warnings", "", ""),
 "A Note on Federal Drug Sentencing": ("drug-sentencing", "", ""),
 "Letter to Judge Engelmayer on superseding indictments": ("engelmayer-letter", "", ""),
})

# EPSTEIN_FIX: generic builder — attach the Maxwell brief to the Epstein drawer via "briefs" on a non-case item
_e = next(i for i in ITEMS["books"] if i["t"] == "Epstein non-prosecution agreement")
_e["html"] = _e["html"] + "\n<h4>How it was litigated</h4>"
_e["briefs_after"] = ["maxwell"]

OVERVIEW = """
<p class="ov-lede">As the professor noted in Class 22, about 97% of criminal cases end in a guilty plea rather than a trial. This unit asks what makes a plea valid, how hard the government may push a defendant to plead, what happens when the government breaks its side of the bargain, and what the defendant must be told, by the court, the prosecutor and his own lawyer, before giving up a trial.</p>
<div class="ov-grid">
  <section>
    <h4>What the unit covers</h4>
    <ul>
      <li><b>A valid plea.</b> The record must show the plea was voluntary and knowing (<i>Boykin</i>). Rule 11 sets out the judge's colloquy (the questioning in open court) and keeps judges out of negotiations (<i>Werker</i>). A defendant may plead guilty while maintaining innocence if there is strong evidence of guilt (<i>Alford</i>, <i>In re Cross</i>).</li>
      <li><b>Pressure to plead.</b> A penalty that exists only to discourage trial is unconstitutional (<i>Jackson</i>), but a plea is not involuntary just because it avoids a harsher sentence (<i>Brady</i>). Prosecutors may threaten more serious charges during bargaining (<i>Bordenkircher</i>), while vindictive punishment for exercising a right after the fact is presumed unconstitutional in some settings (<i>Pearce</i>, <i>Perry</i>) but not in others (<i>Goodwin</i>, <i>McCullough</i>). A judge can overcome the presumption by pointing to conduct or events after the first sentence (<i>Wasman</i>).</li>
      <li><b>Broken promises.</b> When the prosecutor breaks a plea promise, the defendant gets specific performance or withdrawal of the plea (<i>Santobello</i>). A promise to \"recommend\" is kept even if made without enthusiasm (<i>Benchimol</i>).</li>
      <li><b>Disclosure and advice.</b> The prosecution need not disclose impeachment evidence before a plea (<i>Ruiz</i>). Defense counsel must advise of clear deportation consequences (<i>Padilla</i>), communicate formal offers (<i>Frye</i>), and give competent advice on rejecting them (<i>Lafler</i>).</li>
    </ul>
  </section>
  <section>
    <h4>Questions to be ready for</h4>
    <ul>
      <li>Does the record show a knowing and voluntary plea, and a factual basis?</li>
      <li>Was the threat made during negotiations (allowed) or as punishment after the defendant exercised a right (presumed vindictive in some settings)?</li>
      <li>What remedy fits a broken promise: specific performance or withdrawal?</li>
      <li>Under <i>Strickland</i>, what is prejudice in the plea context: a reasonable probability the defendant would have taken the offer, or would have gone to trial?</li>
      <li>Policy: is plea bargaining coercive, and should defendants get exculpatory evidence before pleading?</li>
    </ul>
  </section>
</div>
<p class="ov-lines"><span class="ov-label">Synthesis</span><a class="goto" href="#u6-l-valid">What makes a plea valid</a><a class="goto" href="#u6-l-pressure">Pressure to plead</a><a class="goto" href="#u6-l-promises">Broken promises</a><a class="goto" href="#u6-l-disclosure">What the defendant must be told</a></p>
"""

# Basis notes corrected by the provenance review (Dec 2026)
B['boykin']["basis"] = 'Written from the packet text (pp. 101–102). The dissent\'s reasoning, the "plain error" wording, the State\'s argument and the later history (<i>Parke v. Raley</i>) are from general knowledge.'
B['alford']["basis"] = 'Written from the packet text (pp. 103–104) and Class 21. The lower-court history and the separate opinions are from general knowledge.'
B['pearce']["basis"] = "Written from the packet text (pp. 116–118) and Class 22. The companion case (<i>Rice</i>), the credit-for-time-served rule and the parties' arguments are from general knowledge."
B['padilla']["basis"] = "Written from the packet note (pp. 134–135), which quotes the majority and Justice Scalia's dissent, and from Class 24. The facts, procedural posture, Justice Alito's concurrence and later history are from general knowledge."
