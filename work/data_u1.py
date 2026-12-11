L1, L2, L3 = "u1-l1", "u1-l2", "u1-l3"
def P(pages, extra=""): return f"Written from the packet text (Unit 1 pp. {pages}){extra}."

B = {}
B["mclaughlin"] = dict(name="<i>County of Riverside v. McLaughlin</i>", basis=P("36–40") + " Class 2 also covered it", f=[
 "500 U.S. 44 (1991), U.S. Supreme Court. Opinion by Justice O'Connor. Justice Marshall (joined by Blackmun and Stevens) and Justice Scalia dissented.",
 "Riverside County, California, combined the probable-cause determination for people arrested without a warrant with arraignment. Arraignment had to occur within two days of arrest, not counting weekends and holidays, so a person arrested before a holiday weekend could wait up to seven days to see a judge.",
 "A class action under 42 U.S.C. § 1983. The district court ordered probable-cause hearings within 36 hours, and the Ninth Circuit affirmed.",
 "How promptly must a person arrested without a warrant receive a judicial determination of probable cause under <i>Gerstein v. Pugh</i>?",
 "The class: <i>Gerstein</i> requires a hearing as soon as the administrative steps of arrest are complete. The county: it may combine the hearing with other pretrial proceedings, which takes time.",
 "A jurisdiction that provides a probable-cause determination within 48 hours of a warrantless arrest generally complies with <i>Gerstein</i>'s promptness requirement. After 48 hours, the burden shifts to the government to show a bona fide emergency or other extraordinary circumstance.",
 "Riverside's policy violated the Fourth Amendment because it did not ensure a determination within 48 hours. Weekends and holidays do not excuse delay.",
 "<i>Gerstein</i> struck a balance: states may combine the probable-cause hearing with other proceedings such as bail and arraignment, but not indefinitely. A hearing within 48 hours can still be unreasonable if delayed for an improper reason, such as gathering more evidence to justify the arrest or ill will.",
 "Vacated and remanded.",
 "None ordered by the Court. On remand, the lower courts were to decide whether the County's handling of early-week arrests was delay for delay's sake. The Court did not decide the remedy for a delayed hearing in a criminal case.",
 "Justice Scalia dissented: the Fourth Amendment requires the hearing as soon as the arrest's administrative steps are done, which should never take more than 24 hours. Justice Marshall dissented: the hearing must come immediately after those steps.",
 "The 48-hour rule governs nationwide. <i>Powell v. Nevada</i> (1994) held that it applies to cases pending when <i>McLaughlin</i> was decided. Federal Rule 5 requires an initial appearance \"without unnecessary delay.\""])
B["stack"] = dict(name="<i>Stack v. Boyle</i>", basis=P("41–42") + " Class 2 also covered it", f=[
 "342 U.S. 1 (1951), U.S. Supreme Court. Opinion by Chief Justice Vinson. Justice Jackson, joined by Justice Frankfurter, concurred.",
 "Twelve defendants were charged with conspiring to advocate the violent overthrow of the government under the Smith Act. Bail was fixed at $50,000 each, far more than usual for such offenses, The government's only evidence was that four people previously convicted under the Smith Act in New York had forfeited bail; nothing linked them to these defendants.",
 "The defendants moved to reduce bail, offering statements about their finances, families, health and records. At a hearing, the judge examined them and the government cross-examined them; their statements went uncontradicted. The district court denied the motion. The Court of Appeals affirmed denial of habeas corpus.",
 "Was bail fixed in a uniform, high amount without reference to each defendant's circumstances \"excessive\" under the Eighth Amendment?",
 "Defendants: the amount was not based on any evidence about them. Government: the defendants were part of a conspiracy whose members had fled.",
 "The right to release before trial is conditioned on giving adequate assurance that the defendant will appear. Bail set higher than an amount reasonably calculated to ensure appearance is \"excessive.\" It must be based on standards relevant to that purpose, applied to each defendant.",
 "Bail was not fixed by proper methods. The defendants' remedy was a motion to reduce bail, with appeal from its denial, rather than habeas corpus.",
 "Bail serves to secure the defendant's presence at trial. Unless the right to bail before trial is preserved, the presumption of innocence would lose its meaning. Treating defendants as a group, on the government's suspicion that they might flee, is arbitrary.",
 "Vacated and remanded so the defendants could pursue a motion to reduce bail.",
 "A hearing on a motion to reduce bail, with appeal from any denial.",
 "Justice Jackson concurred: bail must be fixed by the circumstances of each defendant. Setting it high enough to ensure detention is a denial of bail.",
 "The basic statement of the purpose of bail. <i>Salerno</i> (1987) read <i>Stack</i> as not forbidding detention based on danger."])
B["bandy"] = dict(name="<i>Bandy v. United States</i>", basis=P("43") + " Class 2 also covered it", f=[
 "81 S. Ct. 197 (1960). In-chambers opinion of Justice Douglas, sitting as Circuit Justice.",
 "Bandy was convicted of federal crimes and sought release on personal recognizance pending his appeal because he could not afford the bail that had been set.",
 "Application to the Circuit Justice for release.",
 "May a defendant be kept in jail only because he cannot afford bail?",
 "Bandy: he cannot raise the money, so the bail requirement works as detention. Government: it did not object to release on a $5,000 bond, but it opposed an unsecured bond as too great a risk.",
 "Justice Douglas suggested that an indigent may be denied release only when bail is the only way to ensure appearance. He said the right to release is heavily favored and that, in a proper case, the requirement of security for the bond may be dispensed with, because ties to the community may deter flight as well as the threat of forfeiture.",
 "Justice Douglas denied the application without prejudice to renewing it in the Court of Appeals or the District Court. He said the right to release is heavily favored and that security may be dispensed with in a proper case.",
 "The traditional system assumes that threat of forfeiting property deters flight. \"Can an indigent be denied freedom, where a wealthy man would not, because he does not happen to have enough property to pledge for his freedom?\" For an indigent, other deterrents, such as family and job, may be enough.",
 "Application denied without prejudice.",
 "None; Bandy could renew the application in the Court of Appeals or the District Court.",
 "None.",
 "Prompted the 1960s bail reform movement, including the Bail Reform Act of 1966, which favored release on recognizance."])
B["odonnell"] = dict(name="<i>ODonnell v. Harris County</i>", basis=P("44–46") + " Class 2 also covered it", f=[
 "892 F.3d 147 (5th Cir. 2018).",
 "Harris County, Texas (Houston), used a secured-bail schedule for misdemeanor arrestees. Hearing officers mechanically applied the schedule, so poor arrestees stayed in jail while those who could pay were released within hours.",
 "A class action by misdemeanor arrestees. The district court granted a broad preliminary injunction.",
 "Does a bail system that automatically detains indigent misdemeanor defendants who cannot pay a scheduled amount violate due process and equal protection?",
 "Arrestees: the system jails people only because they are poor. County: it follows state law setting bail amounts.",
 "Texas law creates a liberty interest in individualized bail decisions. Due process requires notice, an opportunity to be heard and present evidence, and an impartial decision-maker, with a hearing within 48 hours of arrest. The court declined to require a written statement of reasons. Detaining an indigent arrestee who cannot pay, when a wealthier arrestee would be released, violates equal protection.",
 "The county's procedures violated due process and equal protection, but the injunction was overbroad.",
 "Hearing officers were legally barred from mechanically applying the bail schedule, yet did so. The county must evaluate each arrestee's circumstances case by case, considering ability to pay.",
 "Affirmed in part, vacated in part, remanded to narrow the injunction.",
 "A narrower injunction requiring individualized hearings.",
 "None noted in the packet.",
 "The case later settled with a consent decree overhauling Harris County's misdemeanor bail system (2019)."])
B["boustani"] = dict(name="<i>United States v. Boustani</i>", basis=P("47–50") + " Class 2 also covered it", f=[
 "932 F.3d 79 (2d Cir. 2019).",
 "Boustani, a wealthy Lebanese citizen with no ties to the United States, was charged with fraud and money laundering in a $2 billion scheme involving Mozambique loans. He proposed release on a large bond, home detention and armed private guards he would pay for.",
 "The district court found him a serious flight risk and denied bail twice. He appealed.",
 "Does the Bail Reform Act require a court to release a defendant who can pay for private guards to ensure his appearance?",
 "Boustani: privately funded guards reasonably assure his appearance. Government: they effectively create a private jail available only to the rich.",
 "The Bail Reform Act does not permit a two-tiered system in which defendants of lesser means are detained while wealthy defendants are released to self-funded private jails. A private-security condition is allowed only where, but for his wealth, the defendant would not have been detained. If a similarly situated defendant of lesser means would be detained, a wealthy defendant cannot buy his way out.",
 "Detention was affirmed.",
 "Fairness requires that the law protect rich and poor defendants equally. Such conditions are \"a less onerous form of detention available only to the wealthy.\" Here the district court did not rely mainly on Boustani's wealth in finding him a flight risk, and a similarly situated defendant of lesser means would surely be detained.",
 "Affirmed.",
 "Continued detention.",
 "None noted in the packet.",
 "Boustani was acquitted at trial in December 2019."])
B["salerno"] = dict(name="<i>United States v. Salerno</i>", basis=P("51–57") + " Class 3 also covered it", f=[
 "481 U.S. 739 (1987), U.S. Supreme Court. Opinion by Chief Justice Rehnquist. Justice Marshall (joined by Justice Brennan) and Justice Stevens dissented.",
 "Anthony Salerno and Vincent Cafaro, the reputed boss and a captain of the Genovese crime family, were charged under RICO with fraud, extortion, gambling and conspiracy to murder. The government moved to detain them under the Bail Reform Act of 1984, arguing that no conditions would protect the community.",
 "The district court ordered detention. The Second Circuit held the dangerousness provision facially unconstitutional under substantive due process.",
 "Does the Bail Reform Act's authorization of pretrial detention based on future dangerousness violate due process or the Excessive Bail Clause on its face?",
 "Defendants: detention before conviction for dangerousness is punishment without trial and denies bail. Government: it is regulation, not punishment, with strong procedural safeguards.",
 "Pretrial detention under the Act is regulatory, not punitive. When the government proves by clear and convincing evidence, after an adversary hearing, that an arrestee presents an identified and articulable threat to an individual or the community, and that no release conditions can dispel it, detention is consistent with due process. A facial challenger must show no set of circumstances under which the Act would be valid.",
 "The Act is facially constitutional under the Due Process Clause and the Eighth Amendment.",
 "Congress's purpose was to prevent danger, not punish. Detention is limited to serious crimes, subject to speedy-trial limits, and imposed only after a full hearing with counsel, findings and appellate review. Government interests can outweigh individual liberty in regulatory settings. The Excessive Bail Clause does not grant a right to bail. It only requires that conditions not be excessive in light of the government's legitimate interest, which may include safety.",
 "Reversed.",
 "Detention orders upheld.",
 "Justice Marshall: detention based on predicted dangerousness abandons the presumption of innocence. It is \"an ominous exercise in demolition.\" Justice Stevens: if dangerousness justified detention, it would justify detaining people not charged with any crime.",
 "The foundation of modern federal pretrial detention. States such as New Jersey (2017) adopted similar dangerousness-based systems while ending cash bail."])
B["watkins"] = dict(name="<i>United States v. Watkins</i>", basis=P("58–67"), f=[
 "940 F.3d 152 (2d Cir. 2019). Opinion by Judge Cabranes.",
 "Watkins was charged with possession of ammunition by a felon. The underlying conduct involved firing a gun. The government sought a detention hearing.",
 "A magistrate judge ordered detention, and the district court affirmed. Watkins appealed and moved for bail.",
 "Under 18 U.S.C. § 3142(f)(1)(E), which allows a detention hearing for a felony that \"involves the possession or use of a firearm,\" may the court look at the conduct underlying the charge, or only at the elements of the offense?",
 "Watkins: courts must use a \"categorical approach\" based on the elements, and possession of ammunition does not involve a firearm. Government: the court may consider the actual conduct.",
 "The government must first establish, by a preponderance of the evidence, that it is entitled to a detention hearing under § 3142(f), which limits detention to the most serious cases. To detain, it must then show by clear and convincing evidence that no conditions will assure safety. In deciding whether an offense \"involves\" the possession or use of a firearm, a judge may consider the conduct underlying the charged offense.",
 "Watkins's conduct involved the use of a firearm, so the government was entitled to a hearing.",
 "Under § 3142(f)(1)(A) the court applies the categorical approach and looks only at the elements; on that approach, possessing ammunition is a crime of violence. Under § 3142(f)(1)(E), the word \"involves\" refers to factual details such as a minor victim or a firearm, so the court may look at the underlying conduct.",
 "Affirmed; bail denied.",
 "Continued detention.",
 "None noted in the packet.",
 "Shows the two-step structure of federal detention: first the gateway to a hearing under § 3142(f), then the detention finding under § 3142(e)."])
B["daniels"] = dict(name="<i>United States v. Daniels</i>", basis=P("68"), f=[
 "772 F.2d 382 (7th Cir. 1985). Opinion by Judge Easterbrook.",
 "Daniels was charged with running a drug operation that included bribing police. He had convictions for armed robbery, aggravated kidnapping and murder, and was arrested on new charges each time he was released.",
 "The magistrate ordered detention because Daniels did not rebut the statutory presumption of dangerousness that arises from probable cause to believe he committed a serious drug offense (§ 3142(e)). The district court agreed.",
 "May a defendant who is unlikely to flee be detained as dangerous under the Bail Reform Act?",
 "Daniels: he is a lifelong Chicago resident who never fled. Government: he is a danger to the community.",
 "Flight risk and danger are separate grounds for detention. A defendant who will appear for trial may still be detained if he is dangerous and does not rebut the presumption.",
 "Detention affirmed.",
 "Daniels introduced no evidence to rebut the presumption, and his record showed he committed crimes whenever released. That he always returned to Chicago and the police could find him did not address danger.",
 "Affirmed.",
 "Continued detention.",
 "None.",
 "Illustrates the presumption of dangerousness for serious drug offenses in § 3142(e)."])
B["furgal"] = dict(name="<i>State v. Furgal</i>", basis=P("69–71"), f=[
 "161 N.H. 206, 13 A.3d 272 (N.H. 2010). Opinion by Justice Duggan.",
 "Furgal was indicted for second-degree murder in a fatal stabbing. A New Hampshire statute required that a person charged with an offense punishable by life imprisonment be held without bail when \"the proof is evident or the presumption great.\"",
 "The trial court upheld the statute and denied bail. Furgal appealed.",
 "Is a statute denying bail in life-imprisonment cases when the proof is evident constitutional, and what standard of proof does \"proof is evident or presumption great\" require?",
 "Furgal: the statute denies bail without an individual finding of danger or flight risk. State: the common law long allowed denial of bail in capital cases on the strength of the evidence.",
 "The statute is facially constitutional. The state must show by clear and convincing evidence that the proof is evident or the presumption great.",
 "Affirmed; Furgal was held without bail.",
 "There is a long tradition of denying bail in the most serious cases based on the strength of the evidence alone. Probable cause would add nothing, since no one can be held without it. Proof beyond a reasonable doubt is reserved for trial. Clear and convincing evidence is the middle ground.",
 "Affirmed.",
 "Detention.",
 "None noted in the packet.",
 "Illustrates state \"capital offense\" bail exceptions, a different model from the federal Act."])

ITEMS = {
"courts": [
 dict(k="mclaughlin", g="County of Riverside v. McLaughlin|Riverside v. McLaughlin|McLaughlin", t="<i>County of Riverside v. McLaughlin</i>", m="U.S. · 1991", s="A person arrested without a warrant must generally get a judicial probable-cause determination within 48 hours. After that, the government must justify the delay.", src="Packet pp. 36–40 · Class 2", line=L1, briefs=["mclaughlin"]),
 dict(k="stack", g="Stack v. Boyle|Stack", t="<i>Stack v. Boyle</i>", m="U.S. · 1951", s="Bail is excessive if it is higher than needed to ensure the defendant's appearance, and it must be set for each defendant individually.", src="Packet pp. 41–42 · Class 2", line=L2, briefs=["stack"]),
 dict(k="bandy", g="Bandy v. United States|Bandy", t="<i>Bandy v. United States</i>", m="U.S. (Douglas, J., in chambers) · 1960", s="Justice Douglas questioned whether a poor defendant may be jailed only because he cannot afford bail that a wealthier defendant could post.", src="Packet p. 43 · Class 2", line=L2, briefs=["bandy"]),
 dict(k="odonnell", g="O'Donnell v. Harris County|ODonnell v. Harris County|O'Donnell|ODonnell", t="<i>ODonnell v. Harris County</i>", m="5th Cir. · 2018", s="Applying a bail schedule mechanically, so that poor misdemeanor arrestees stay jailed while others pay and leave, violates due process and equal protection.", src="Packet pp. 44–46 · Class 2", line=L2, briefs=["odonnell"]),
 dict(k="boustani", g="United States v. Boustani|Boustani", t="<i>United States v. Boustani</i>", m="2d Cir. · 2019", s="The Bail Reform Act does not require release to a privately paid \"jail\" of armed guards, which would create a two-tier system for rich and poor.", src="Packet pp. 47–50 · Class 2", line=L2, briefs=["boustani"]),
 dict(k="salerno", g="United States v. Salerno|Salerno", t="<i>United States v. Salerno</i>", m="U.S. · 1987", s="Detaining an arrestee before trial because he is dangerous is regulation, not punishment, and the Bail Reform Act's procedures make it constitutional on its face.", src="Packet pp. 51–57 · Class 3", line=L3, briefs=["salerno"]),
 dict(k="watkins", g="United States v. Watkins|Watkins", t="<i>United States v. Watkins</i>", m="2d Cir. · 2019", s="To decide whether a charge \"involves\" a firearm and so permits a detention hearing, a judge may look at the conduct behind the charge.", src="Packet pp. 58–67", line=L3, briefs=["watkins"]),
 dict(k="daniels", g="United States v. Daniels|Daniels", t="<i>United States v. Daniels</i>", m="7th Cir. · 1985", s="A defendant who will not flee may still be detained as dangerous if he does not rebut the statutory presumption.", src="Packet p. 68", line=L3, briefs=["daniels"]),
 dict(k="furgal", g="State v. Furgal|Furgal", t="<i>State v. Furgal</i>", m="N.H. · 2010", s="A state may deny bail in life-imprisonment cases when the proof is evident, which the state must show by clear and convincing evidence.", src="Packet pp. 69–71", line=L3, briefs=["furgal"]),
],
"books": [
 dict(k="bra-3142", g="18 U.S.C. § 3142|§ 3142|Bail Reform Act", t="18 U.S.C. § 3142 (Bail Reform Act of 1984)", m="Federal statute", s="The federal release-and-detention statute: release on recognizance or conditions unless they will not assure appearance and safety, with detention after a hearing.", src="Packet pp. 77–83 · Class 3", line=L3, html="""
<dl class="brief-list">
<div><dt>§ 3142(a)–(c): release</dt><dd>The default is release on personal recognizance or an unsecured bond. If that will not reasonably assure appearance or safety, the judge imposes the least restrictive conditions that will (custody of a third party, employment, travel limits, curfew, bond and so on). A judge may not impose a financial condition that results in detention.</dd></div>
<div><dt>§ 3142(f): gateway to a detention hearing</dt><dd>On the government's motion when the charge is (A) a crime of violence, terrorism or sex trafficking; (B) an offense punishable by life or death; (C) a drug offense with a maximum of ten years or more; (D) any felony after two such convictions; or (E) a felony involving a minor victim, a firearm or other dangerous weapon, or failure to register. Or, on the government's motion or the judge's own motion, when there is a serious risk of flight or obstruction.</dd></div>
<div><dt>§ 3142(e): detention</dt><dd>The judge orders detention if no conditions will reasonably assure appearance and safety. Danger must be proved by clear and convincing evidence; flight risk by a preponderance (case law). A rebuttable presumption of detention applies for serious drug and firearm offenses and repeat offenders.</dd></div>
<div><dt>§ 3142(g): factors</dt><dd>The nature of the offense, the weight of the evidence, the defendant's history and characteristics, and the danger release would pose.</dd></div>
<div><dt>Cases applying it</dt><dd><i>Salerno</i>, <i>Watkins</i>, <i>Daniels</i>, <i>Boustani</i>.</dd></div>
</dl>"""),
 dict(k="usc-3148", g="18 U.S.C. § 3148|§ 3148", t="18 U.S.C. § 3148 (violating release conditions)", m="Federal statute · emailed Sept 8", s="A released defendant who violates a release condition faces revocation, detention and contempt.", src="Extra materials (class email, Sept 8)", line=L3, html="""
<dl class="brief-list">
<div><dt>Sanctions</dt><dd>Revocation of release, an order of detention, and prosecution for contempt.</dd></div>
<div><dt>Revocation</dt><dd>On the government's motion, after a hearing, the judge must revoke release if there is probable cause to believe the person committed a crime while released, or clear and convincing evidence of another violation, and either no conditions will assure safety and appearance or the person is unlikely to obey any conditions.</dd></div>
<div><dt>Presumption</dt><dd>Probable cause that the person committed a felony while released creates a rebuttable presumption that no conditions will assure safety.</dd></div>
</dl>"""),
 dict(k="frcp-3-5", g="Rule 3|Rule 5|Fed. R. Crim. P. 5", t="Federal Rules of Criminal Procedure 3 and 5", m="Federal rules", s="How a federal case begins (a complaint under Rule 3) and the initial appearance before a magistrate judge (Rule 5).", src="Supplement · Class 3", line=L1, html="""
<dl class="brief-list">
<div><dt>Rule 3</dt><dd>A complaint is a written statement of the essential facts of the offense, made under oath before a magistrate judge.</dd></div>
<div><dt>Rule 4</dt><dd>If the complaint shows probable cause, the judge issues an arrest warrant or summons.</dd></div>
<div><dt>Rule 5</dt><dd>An arrested person must be taken before a magistrate judge \"without unnecessary delay.\" At the initial appearance the judge informs the defendant of the complaint, the right to counsel and to remain silent, and decides release or detention. After a warrantless arrest, a complaint showing probable cause must be filed promptly (the <i>Gerstein</i> requirement).</dd></div>
<div><dt>Ways a federal case starts</dt><dd>A complaint and warrant (Rules 3–4); a warrantless arrest followed by a complaint (Rule 5(b)); or an indictment and warrant (Rule 9), as in <i>Salerno</i>.</dd></div>
</dl>"""),
 dict(k="pabon-complaint", t="Complaint in <i>United States v. Pabon-Cruz</i>", m="S.D.N.Y. · 2001", s="A sample federal criminal complaint, sworn by a Secret Service agent, used in class to show how a federal case begins.", src="Packet pp. 89–94 · Class 3", line=L1, html="""
<dl class="brief-list">
<div><dt>What it is</dt><dd>A sworn complaint charging an 18-year-old with distributing child pornography through an internet file server, signed before a magistrate judge.</dd></div>
<div><dt>Structure</dt><dd>Counts charging the offenses, then an agent's affidavit setting out the investigation (undercover chats, IP and telephone records, driver's license) to establish probable cause, and a request for an arrest warrant.</dd></div>
<div><dt>Why it is assigned</dt><dd>It illustrates Rule 3: the complaint is the charging document until a grand jury indicts. Class 3 used it to trace the complaint, the cause of action and the judge's sign-off.</dd></div>
</dl>"""),
 dict(k="detention-tables", t="Pretrial detention statistics (Table H-14)", m="U.S. Courts data", s="Federal detention rates by district.", src="Packet pp. 86–88 · Class 3", line=L3, html="""
<dl class="brief-list">
<div><dt>What it shows</dt><dd>Administrative Office of the U.S. Courts data on pretrial release and detention in each federal district.</dd></div>
<div><dt>Points from class</dt><dd>In class, the professor noted that about 60% of S.D.N.Y. defendants were detained, against about 90% in border districts such as S.D. Tex., W.D. Tex. and Arizona, and about 76% nationally. Federal practice involves a great deal of straight detention.</dd></div>
</dl>"""),
],
"commentary": [
 dict(k="hendricks-note", g="Kansas v. Hendricks|Hendricks", t="A Note on <i>Kansas v. Hendricks</i>", m="U.S. · 1997", s="Civil commitment of a sexually violent predator after his prison term satisfies due process when based on dangerousness plus a mental abnormality.", src="Packet p. 72", line=L3, html="""
<dl class="brief-list">
<div><dt>Facts</dt><dd>Kansas's Sexually Violent Predator Act allowed civil commitment of people who, because of a \"mental abnormality\" or \"personality disorder,\" are likely to commit predatory sexual violence. Hendricks, about to be released from prison after child molestation convictions, was found by a jury to be a sexually violent predator and committed until he was \"safe to be at large.\"</dd></div>
<div><dt>Holding</dt><dd>Justice Thomas, for the Court: his diagnosis of pedophilia, a mental abnormality, plus proof of future dangerousness, satisfies due process. Commitment is civil, not punishment.</dd></div>
<div><dt>The note's points</dt><dd>About 20 states and the federal government have similar laws, detaining more than 6,300 people. The note says they fall disproportionately on Black and gay men, and that for many, indefinite confinement amounts to life.</dd></div>
<div><dt>Connection</dt><dd>Like <i>Salerno</i>, detention based on predicted danger is treated as regulatory rather than punitive.</dd></div>
</dl>"""),
 dict(k="counsel-bail-notes", g="Coleman v. Alabama", t="Notes on Right to Counsel at a Bail Hearing", m="Professor's notes and Colbert article", s="Whether the Sixth Amendment guarantees counsel at a bail hearing is unclear, and most states do not provide it.", src="Packet pp. 73–76", line=L1, html="""
<dl class="brief-list">
<div><dt>The law</dt><dd><i>Coleman v. Alabama</i> (1970) applied the right to counsel to preliminary hearings, but <i>Gerstein v. Pugh</i> (1975) held it does not apply to the probable-cause determination made right after arrest, where many states now set bail. Federal Rule 44(a) provides counsel at \"every stage,\" including the initial appearance.</dd></div>
<div><dt>Practice</dt><dd>Douglas Colbert's 1998 study found that only eight states and D.C. guaranteed counsel at bail hearings.</dd></div>
<div><dt>Example (South Carolina)</dt><dd>MB, arrested for a first DUI, had bond set at $1,022 because of DMV fines that turned out not to exist. With no lawyer, she spent 30 days in jail (the maximum sentence), lost her job, and was wrongly tried in absentia. The charge was later dismissed.</dd></div>
<div><dt>Colbert's scenario</dt><dd>A defendant who cannot afford counsel sees a commissioner and then a judge by video, alone, and first meets a public defender 30 days later.</dd></div>
</dl>"""),
 dict(k="berkowitz-article", t="\"Court Group Asked That Berkowitz, Having Job, Be Let Go Without Bail\"", m="N.Y. Times · 1977", s="A pretrial-services agency recommended releasing the \"Son of Sam\" killer on his own recognizance because he had a home and a steady job.", src="Packet pp. 84–85", line=L2, html="""
<dl class="brief-list">
<div><dt>Story</dt><dd>After David Berkowitz's arrest for the \"Son of Sam\" killings, a pretrial agency's point system recommended release on recognizance because he had a permanent residence and a steady job as a postal worker. Mayor Beame publicly denounced the recommendation.</dd></div>
<div><dt>Why it is assigned</dt><dd>It shows the limits of flight-risk-only bail criteria that ignore danger, the gap the 1984 Act's dangerousness provisions were meant to fill.</dd></div>
</dl>"""),
 dict(k="nh-bail-article", t="DeWitt, \"Ayotte touts increased incarceration one year after stricter bail law signed\"", m="New Hampshire Bulletin · Apr. 2026", s="One year after New Hampshire tightened its bail law, more people are being held in jail. Supporters call that success and critics call it needless detention.", src="Extra materials", line=L3, html="""
<dl class="brief-list">
<div><dt>Story</dt><dd>Governor Ayotte and Attorney General Formella praised a 2025 law rolling back the state's earlier bail reform, saying it keeps dangerous people from reoffending. They cited jail populations up 50% in Coös County and 30% in Merrimack County.</dd></div>
<div><dt>Critics</dt><dd>Opponents say the state is now jailing too many people before trial and disrupting their lives.</dd></div>
<div><dt>Connection</dt><dd>The pendulum between release-focused and danger-focused bail policy that runs from <i>Bandy</i> to <i>Salerno</i> to no-cash-bail reforms.</dd></div>
</dl>"""),
 dict(k="ca-bail-article", g="In re Humphrey|Humphrey", t="Lartey, \"Did the California Supreme Court Just Remake the State's Bail System?\"", m="The Marshall Project · May 2026", s="The California Supreme Court held that most defendants have a right to pretrial release, including bail they can realistically afford.", src="Extra materials", line=L2, html="""
<dl class="brief-list">
<div><dt>Story</dt><dd>The case began with a disabled, unhoused man in San Mateo who used a found credit card to buy a $7 cheeseburger. The California Supreme Court ruled unanimously on April 30, 2026, that most people charged with crimes have a right to pretrial release, including cash bail set at an amount they can actually pay, and that prosecutors must show specific cause to keep someone in jail.</dd></div>
<div><dt>Connection</dt><dd>Builds on <i>In re Humphrey</i> (Cal. 2021) and the ability-to-pay concerns of <i>Bandy</i> and <i>ODonnell</i>.</dd></div>
</dl>"""),
],
"lectures": [
 dict(k="class-2", t="Class 2: Initial appearance and bail", m="Sept 14, 2026", s="Prompt probable-cause hearings under <i>Gerstein</i> and <i>McLaughlin</i>, and the traditional bail cases.", src="Class notes 260914", line=L2, html="""
<h4>Key points</h4>
<ul>
<li><i>Gerstein v. Pugh</i> (1975) required a prompt probable-cause determination after a warrantless arrest. <i>McLaughlin</i> set 48 hours as the presumptive limit. Justice Scalia's dissent would have required 24 hours.</li>
<li><i>Stack</i>: bail higher than needed to ensure appearance is excessive.</li>
<li><i>Bandy</i>: Douglas questioned whether a poor person can be jailed where a rich one would go free.</li>
<li><i>ODonnell</i>: officers may not mechanically apply a bail schedule. Each arrestee's circumstances must be evaluated.</li>
<li><i>Boustani</i>: no two-tier system of private jails for the wealthy.</li>
<li>The professor noted that bail questions are often settled as a package before reaching the judge.</li>
</ul>"""),
 dict(k="class-3", t="Class 3: Preventive detention", m="Sept 16, 2026", s="<i>Salerno</i> and the Bail Reform Act of 1984, federal detention rates, and the no-cash-bail movement.", src="Class notes 260916", line=L3, html="""
<h4>Key points</h4>
<ul>
<li>There is very little Supreme Court law on bail. After <i>Salerno</i>, there has been almost none.</li>
<li>How a federal case starts: a complaint (Rule 3), a warrantless arrest (Rule 5), or an indictment (Rule 9, as in <i>Salerno</i>).</li>
<li><i>Salerno</i> was a facial challenge, the hardest kind: the challenger must show the Act would be invalid in every application. The Court held detention for danger is regulatory, not punishment, and that <i>Stack</i> does not create a right to bail. Marshall dissented.</li>
<li>Federal detention rates: about 60% in S.D.N.Y. and about 90% in border districts.</li>
<li>Three waves of bail reform: the 1960s (<i>Bandy</i>, the 1966 Act); preventive detention (1984 Act, <i>Salerno</i>); and no-cash bail. New Jersey's 2017 reform made release the default, allowed detention for danger or flight by clear and convincing evidence, and set a 180-day limit. The professor reported that pretrial detention fell by about 40% and appearance rates rose.</li>
</ul>"""),
],
"problems": [
 dict(k="u1-problems", t="Pre-trial release problems", m="3 problems", s="Whether to detain or set bail for a credit-card fraudster on probation, a repeat shoplifter who misses court, and an out-of-state swindler of elderly victims.", src="Packet p. 95", line=L3, html="""
<dl class="brief-list">
<div><dt>1. Himler</dt><dd>A 23-year-old with Irish ties, on probation in two states, was caught using stolen credit cards and false ID ($128,000 in fraud). He has a good appearance record and a father willing to act as custodian. May he be detained as a danger given his propensity for fraud? If not, what bail? Who bears the burden, and to what standard? Does unaffordable cash bail violate the 1984 Act? (See <i>United States v. Himler</i>, 3d Cir. 1986.)</dd></div>
<div><dt>2. The shoplifter</dt><dd>Ten shoplifting arrests in four years, six convictions, and seven bench warrants for failing to appear, including in each of his last three cases. What bail, if any?</dd></div>
<div><dt>3. The swindler</dt><dd>A Texas resident with a large home, arrested in New York while meeting a fourth potential victim after swindling three elderly women out of $500,000. First arrest. What bail, if any?</dd></div>
<div><dt>Tools</dt><dd>§ 3142(f) gateway, § 3142(e) and (g), <i>Salerno</i>, <i>Watkins</i>, <i>Daniels</i>, and the bar on financial conditions that result in detention (§ 3142(c)(2)).</dd></div>
</dl>"""),
],
}

SYN_ADD = [
 ("u1-l3", "United States v. Salerno", "United States v. Daniels", "7th Cir. 1985", "applies", "A defendant who is not a flight risk may still be detained as dangerous if he does not rebut the statutory presumption.", "Flight and danger are separate grounds for detention."),
 ("u1-l3", "United States v. Daniels", "State v. Furgal", "N.H. 2010", "applies", "A state may deny bail in life-imprisonment cases when the proof is evident, shown by clear and convincing evidence.", "Some states deny bail on the strength of the evidence, not a danger finding."),
 ("u1-l3", None, "United States v. Watkins", "2d Cir. 2019", "clarifies", "Whether a charge \"involves\" a firearm, and so allows a detention hearing, depends on the conduct behind the charge, not only its elements.", "Federal detention has two steps: a gateway to the hearing, then the detention finding."),
]

OVERVIEW = """
<p class="ov-lede">Between arrest and trial, the defendant is presumed innocent but may still be jailed. This unit asks how quickly an arrested person must see a judge, what bail may be set to ensure he comes back, and when he may be held without bail because he is dangerous.</p>
<div class="ov-grid">
  <section>
    <h4>What the unit covers</h4>
    <ul>
      <li><b>Initial appearance.</b> After a warrantless arrest, a judge must find probable cause promptly (<i>Gerstein</i>), presumptively within 48 hours (<i>McLaughlin</i>). Rules 3 and 5 govern how a federal case begins.</li>
      <li><b>Traditional bail.</b> Bail exists to secure appearance and is \"excessive\" if set higher than that purpose requires (<i>Stack</i>). Courts increasingly question jailing people only because they are poor (<i>Bandy</i>, <i>ODonnell</i>, <i>Boustani</i>).</li>
      <li><b>Preventive detention.</b> The Bail Reform Act of 1984 allows detention for danger after a hearing with clear and convincing proof, and <i>Salerno</i> upheld it as regulation, not punishment. <i>Watkins</i> and <i>Daniels</i> apply the Act, and <i>Furgal</i> shows a state's evidence-based model.</li>
      <li><b>Counsel at bail.</b> Federal law provides it, but whether the Sixth Amendment requires it is unsettled, and many states do not.</li>
    </ul>
  </section>
  <section>
    <h4>Questions to be ready for</h4>
    <ul>
      <li>Who bears the burden at a federal detention hearing, and to what standard, for danger and for flight?</li>
      <li>Which charges open the gateway to a detention hearing under § 3142(f)?</li>
      <li>Can a court set cash bail a defendant cannot meet? (Not as a condition that results in detention, § 3142(c)(2).)</li>
      <li>Policy: should danger be a basis for pretrial detention at all (Rehnquist v. Marshall in <i>Salerno</i>), and how do no-cash-bail reforms change the answer?</li>
    </ul>
  </section>
</div>
<p class="ov-lines"><span class="ov-label">Synthesis</span><a class="goto" href="#u1-l1">How quickly must an arrested person see a judge?</a><a class="goto" href="#u1-l2">How high can a court set bail?</a><a class="goto" href="#u1-l3">When can a court hold a defendant before trial because he is dangerous?</a></p>
"""

# Basis notes corrected by the provenance review (Dec 2026)
B['mclaughlin']["basis"] = "Written from the packet text (Unit 1 pp. 37–39). The district court and Ninth Circuit history, Justice Marshall's dissent and <i>Powell v. Nevada</i> come from general knowledge. Class 2 also covered it"
B['boustani']["basis"] = 'Written from the packet text (Unit 1 pp. 47–49). Background facts and the acquittal come from general knowledge. Class 2 also covered it'
B['bandy']["basis"] = 'Written from the packet text (Unit 1 p. 43). Class 2 also covered it<span class="gk" tabindex="0" title="Not in the course materials (general knowledge). The basis note misdescribes its source. The holding, disposition, remedy and rule draw on the 1961 follow-up opinion, which is not in the materials, and they contradict the packet opinion.">Outside the materials</span>'
