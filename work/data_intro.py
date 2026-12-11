L = "intro-l1"
def P(pages, extra=""): return f"Written from the packet text ({pages}){extra}."

B = {}
B["powell"] = dict(name="<i>Powell v. Alabama</i>", basis=P("Introduction pp. 5–9") + " Class 1 also covered it.", f=[
 "287 U.S. 45 (1932), U.S. Supreme Court. Opinion by Justice Sutherland. Justices Butler and McReynolds dissented.",
 "Seven young Black men (among the \"Scottsboro boys\") were charged in Alabama with raping two white girls. They were tried in three groups within days of their arrests, in a hostile atmosphere, and sentenced to death. The trial judge had appointed \"all the members of the bar\" to arraign them, and on the morning of trial an out-of-state lawyer who had not prepared appeared alongside a local lawyer. No lawyer was definitely named to represent them until the morning of trial, so from arraignment to trial they had no real help from counsel in consultation, investigation or preparation.",
 "The Alabama Supreme Court affirmed. The Supreme Court agreed to hear the case.",
 "Did the failure to give the defendants effective counsel deny them due process of law under the Fourteenth Amendment?",
 "Defendants: they were denied a fair trial, an impartial jury and counsel. Alabama: counsel was appointed and the state's procedure met due process.",
 "Due process includes the right to be heard, and the right to be heard would be of little use if it did not include the right to be heard by counsel. In a capital case, when the defendant cannot hire a lawyer and cannot adequately defend himself because of ignorance, illiteracy or the like, the court must appoint counsel, whether or not he asks.",
 "The defendants were denied due process. The duty to appoint counsel is not discharged by an appointment made too late, or under circumstances that prevent effective aid in preparing and trying the case.",
 "From arraignment to trial, the most critical period, the defendants had no real representation. Even an intelligent layman lacks the skill to defend himself. Given the defendants' youth, illiteracy, the hostile public and the capital charge, counsel was a basic requirement of a fair hearing.",
 "Reversed and remanded.",
 "New trials.",
 "Justice Butler, joined by Justice McReynolds, dissented: the record did not show the defendants were denied counsel or a fair trial.",
 "<i>Betts v. Brady</i> (1942) refused to extend <i>Powell</i> to all felony cases. <i>Gideon v. Wainwright</i> (1963) did so, incorporating the Sixth Amendment right to counsel. See Unit 3."])
B["palko"] = dict(name="<i>Palko v. Connecticut</i>", basis=P("Introduction pp. 10–12") + " Class 1 also covered it.", f=[
 "302 U.S. 319 (1937), U.S. Supreme Court. Opinion by Justice Cardozo. Justice Butler dissented.",
 "Palko was charged with first-degree murder. The jury convicted him of second-degree murder, and he was sentenced to life. A Connecticut statute let the state appeal in criminal cases. The state supreme court found errors in the trial and ordered a new trial, at which Palko was convicted of first-degree murder and sentenced to death.",
 "The Connecticut Supreme Court affirmed the second conviction. The Supreme Court agreed to hear the case.",
 "Does the Fourteenth Amendment's Due Process Clause bar a state from retrying a defendant after the state wins an appeal for trial error?",
 "Palko (through David Goldstein): the Fourteenth Amendment makes all of the first eight amendments, including double jeopardy, binding on the states. Connecticut: due process does not incorporate every federal guarantee.",
 "Due process protects only those rights \"implicit in the concept of ordered liberty,\" whose abolition would violate a \"principle of justice so rooted in the traditions and conscience of our people as to be ranked as fundamental.\"",
 "The retrial did not violate due process. Letting the state appeal so that a trial free of substantial legal error can occur is not a hardship \"so acute and shocking that our polity will not endure it.\"",
 "Some guarantees, such as free speech and the right to counsel in <i>Powell</i>, are fundamental and bind the states. Others, such as jury trial, grand jury indictment and freedom from compelled self-incrimination, are valuable but not essential to ordered liberty. Connecticut only asked for a trial free of error, not to wear the defendant down with repeated prosecutions.",
 "Affirmed.",
 "None. Palko was executed in 1938.",
 "Justice Butler dissented without opinion.",
 "Overruled by <i>Benton v. Maryland</i> (1969), which incorporated the Double Jeopardy Clause. The \"fundamental fairness\" approach gave way to selective incorporation."])
B["timbs"] = dict(name="<i>Timbs v. Indiana</i>", basis=P("Introduction pp. 13–19"), f=[
 "586 U.S. 146 (2019), U.S. Supreme Court. Opinion by Justice Ginsburg, unanimous. Justice Gorsuch concurred. Justice Thomas concurred in the judgment.",
 "Timbs pleaded guilty in Indiana to dealing in a controlled substance and conspiracy to commit theft. When arrested, he had a $42,000 Land Rover bought with life-insurance proceeds. The state sought civil forfeiture of the vehicle, although the maximum fine for his offense was $10,000.",
 "The trial court held the forfeiture grossly disproportionate and so an excessive fine, and the Court of Appeals of Indiana affirmed. The Indiana Supreme Court reversed without deciding excessiveness, holding that the Excessive Fines Clause limits only federal action and does not apply to the states.",
 "Is the Eighth Amendment's Excessive Fines Clause incorporated against the states through the Fourteenth Amendment?",
 "Timbs: protection against excessive fines is fundamental and deeply rooted. Indiana: even if the clause is incorporated, it should not apply to civil in rem forfeitures, and the Court should decide that question first.",
 "A Bill of Rights protection is incorporated if it is fundamental to our scheme of ordered liberty or deeply rooted in this Nation's history and tradition. Once incorporated, it applies to the states exactly as to the federal government.",
 "The Excessive Fines Clause is incorporated and applies to the states.",
 "The protection traces from Magna Carta through the English Bill of Rights and colonial and state constitutions. Excessive fines can be used to retaliate against or chill speech and to raise revenue. <i>Austin v. United States</i> (1993) already held that civil forfeitures are fines when at least partly punitive, and the Court would not revisit that.",
 "Vacated and remanded.",
 "The Indiana courts were to decide whether forfeiting the vehicle was excessive.",
 "Justice Gorsuch: the right might more appropriately be incorporated through the Privileges or Immunities Clause. Justice Thomas: incorporation should rest on the Privileges or Immunities Clause, not the Due Process Clause.",
 "On remand, the Indiana Supreme Court set out a proportionality test, and in 2020 the trial court ordered the vehicle returned. <i>Timbs</i> is the most recent incorporation decision covered in the course."])

ITEMS = {
"courts": [
 dict(k="powell", g="Powell v. Alabama|Powell", t="<i>Powell v. Alabama</i>", m="U.S. · 1932", s="In a capital case, a state must appoint counsel for a defendant who cannot hire one and cannot defend himself, and the appointment must allow real preparation.", src="Packet pp. 5–9 · Class 1", line=L, briefs=["powell"]),
 dict(k="palko", g="Palko v. Connecticut|Palko", t="<i>Palko v. Connecticut</i>", m="U.S. · 1937", s="Due process binds the states only to rights \"implicit in the concept of ordered liberty.\" A retrial after the state wins an appeal is not so shocking that it violates due process.", src="Packet pp. 10–12 · Class 1", line=L, briefs=["palko"]),
 dict(k="timbs", g="Timbs v. Indiana|Timbs", t="<i>Timbs v. Indiana</i>", m="U.S. · 2019", s="The Excessive Fines Clause is incorporated against the states, and it applies to civil forfeitures that are partly punitive.", src="Packet pp. 13–19", line=L, briefs=["timbs"]),
],
"books": [
 dict(k="const-provisions", t="Constitutional provisions", m="U.S. Const.", s="The text of the constitutional provisions the course applies: Article III's jury and venue clause and the Fifth, Sixth and Eighth Amendments.", src="Packet p. 2", line=L, html="""
<dl class="brief-list">
<div><dt>Art. III, § 2, cl. 3</dt><dd>All federal crimes, except impeachment, are tried by jury in the state where committed.</dd></div>
<div><dt>Fifth Amendment</dt><dd>Grand jury indictment for serious federal crimes, protection against double jeopardy, the privilege against self-incrimination, and due process.</dd></div>
<div><dt>Sixth Amendment</dt><dd>A speedy and public trial by an impartial jury of the state and district, notice of the charge, confrontation, compulsory process, and the assistance of counsel.</dd></div>
<div><dt>Eighth Amendment</dt><dd>No excessive bail, excessive fines, or cruel and unusual punishment.</dd></div>
<div><dt>Fourteenth Amendment (quoted in Vladeck, p. 20)</dt><dd>No state may abridge the privileges or immunities of citizens, or deprive any person of life, liberty or property without due process, or deny equal protection. Incorporation runs through the Due Process Clause.</dd></div>
</dl>"""),
],
"commentary": [
 dict(k="first-revolution", g="Cancemi v. People", l="Cancemi", t="A Note on the \"First Criminal Procedure Revolution\"", m="Professor's note", s="Before the Warren Court, a first revolution turned procedural requirements into personal rights that defendants could waive, forfeit and trade, which made plea bargaining possible.", src="Packet p. 4", line=L, html="""
<dl class="brief-list">
<div><dt>Thesis</dt><dd>Professor Emma Kaufman (139 Harv. L. Rev. 543 (2025)) argues that the Warren Court revolution was the second one. The first came in the late nineteenth century, when rules of criminal procedure went from jurisdictional requirements to rights that could be \"waived, forfeited and traded.\"</dd></div>
<div><dt>The old approach</dt><dd><i>Cancemi v. People</i> (N.Y. 1858): the defendant consented to an 11-member jury and was convicted. The Court of Appeals reversed. Neither party could consent to a different tribunal, because trial must be in the mode the constitution and law provide.</dd></div>
<div><dt>The change</dt><dd>From the 1870s, venue, jury trial, counsel, presence and silence became individual rights that could be given up. State courts led and federal courts followed.</dd></div>
<div><dt>Why</dt><dd>Efficiency: swelling dockets. Waiver made possible waivers of indictment, bench trials, trials in absentia and plea bargaining. The rise of defense counsel also lessened the need to protect defendants from their own choices.</dd></div>
<div><dt>New York today</dt><dd>New York's constitution has allowed jury waiver since 1939. In <i>People v. Sergeant</i> (2025), the Court of Appeals held that a defendant can forfeit his right to a 12-person jury by egregious misconduct (intimidating a juror at home).</dd></div>
<div><dt>Connection</dt><dd>This is the foundation of the waiver and plea-bargaining themes: see Units 3, 4 and 6.</dd></div>
</dl>"""),
 dict(k="vladeck-slaughterhouse", g="Slaughterhouse Cases|The Slaughterhouse Cases|Slaughter-House Cases", l="Slaughterhouse", t="Vladeck, <i>The Slaughterhouse Cases</i>", m="Essay · 2023", s="On the 150th anniversary of the <i>Slaughterhouse Cases</i>, an argument that the 5–4 decision gutted the Privileges or Immunities Clause and pushed rights into the Due Process Clause.", src="Packet pp. 20–25", line=L, html="""
<dl class="brief-list">
<div><dt>The case</dt><dd><i>The Slaughterhouse Cases</i> (1873): New Orleans butchers challenged a state-granted slaughterhouse monopoly. A 5–4 majority, per Justice Miller, read the Privileges or Immunities Clause narrowly, protecting only rights of national citizenship such as travel to the seat of government, protection on the high seas, and use of the navigable waters.</dd></div>
<div><dt>The dissents</dt><dd>Justice Field accused the majority of making the clause \"a vain and idle enactment, which accomplished nothing.\"</dd></div>
<div><dt>Vladeck's argument</dt><dd>It was no coincidence that the Court watered down the Reconstruction amendments as Reconstruction itself collapsed. By emptying the Privileges or Immunities Clause, the Court left the Due Process Clause as the only route for applying the Bill of Rights to the states, which is why incorporation runs through \"substantive due process,\" an unsatisfying analytical home.</dd></div>
<div><dt>Today</dt><dd>Justices Thomas and Gorsuch would revive the Privileges or Immunities Clause as the basis for incorporation (see their opinions in <i>Timbs</i>).</dd></div>
</dl>"""),
 dict(k="incorp-approaches", t="Three approaches to incorporation", m="Professor's outline", s="Fundamental fairness, total incorporation and selective incorporation, with the pre-Warren and Warren-era cases for each.", src="Packet pp. 26–28 · Class 1", line=L, html="""
<dl class="brief-list">
<div><dt>Fundamental fairness</dt><dd>Due process requires the states to follow principles \"implicit in the concept of ordered liberty,\" judged case by case (Cardozo, Frankfurter). <i>Palko</i>.</dd></div>
<div><dt>Total incorporation</dt><dd>The Fourteenth Amendment makes the whole Bill of Rights binding on the states (Justice Black, dissenting in <i>Adamson v. California</i>, 1947).</dd></div>
<div><dt>Selective incorporation</dt><dd>If a guarantee is fundamental to an Anglo-American regime of ordered liberty, it applies to the states \"jot-for-jot\" with the federal standard (Justice Brennan in <i>Ohio ex rel. Eaton v. Price</i>, 1960). This approach won.</dd></div>
<div><dt>Federalism</dt><dd>Justice Brandeis's \"laboratory of the states\" warning (<i>New State Ice Co. v. Liebmann</i>, 1932, dissenting) cuts against forcing uniform rules on the states.</dd></div>
<div><dt>Pre-Warren cases</dt><dd><i>Hurtado</i> (1884, no grand jury requirement); <i>Maxwell v. Dow</i> (1900, eight-person jury allowed); <i>Twining</i> (1908, comment on silence allowed); <i>Moore v. Dempsey</i> (1923, mob-dominated trial); <i>Tumey v. Ohio</i> (1927, impartial judge); <i>Powell</i> (1932); <i>Mooney v. Holohan</i> (1935, perjured testimony); <i>Palko</i> (1937); <i>Betts v. Brady</i> (1942); <i>In re Oliver</i> (1948, public trial).</dd></div>
<div><dt>Warren Court incorporation</dt><dd><i>Robinson v. California</i> (1962, cruel and unusual punishment); <i>Gideon</i> (1963, counsel); <i>Ker v. California</i> (1963, searches); <i>Malloy v. Hogan</i> (1964, self-incrimination); <i>Pointer v. Texas</i> (1965, confrontation); <i>Klopfer</i> (1967, speedy trial); <i>Washington v. Texas</i> (1967, compulsory process); <i>Duncan</i> (1968, jury); <i>Benton</i> (1969, double jeopardy).</dd></div>
<div><dt>Not incorporated</dt><dd>The Fifth Amendment grand jury requirement and the Seventh Amendment civil jury.</dd></div>
</dl>"""),
 dict(k="intro-charts", t="Court composition, crime rates and politics", m="Charts and tables", s="Charts of Supreme Court membership from 1940 to 1985, U.S. crime rates since 1960, party-platform attention to crime, and Justices' voting records in criminal cases.", src="Packet pp. 3, 29–33 · Class 1", line=L, html="""
<dl class="brief-list">
<div><dt>p. 3: Court membership, 1940–1985</dt><dd>Shows the Warren Court majority (Warren, Black, Douglas, Brennan, Goldberg, then Fortas and Marshall) that drove incorporation.</dd></div>
<div><dt>pp. 29–30: Crime rates</dt><dd>U.S. crime rates per 100,000 people from 1960, showing the sharp rise in the 1960s as the Court expanded defendants' rights.</dd></div>
<div><dt>p. 31: Party platforms</dt><dd>The share of party platforms devoted to criminal justice. 1968 marks the turn, with law-and-order politics in the Nixon campaign.</dd></div>
<div><dt>pp. 32–33: Voting records</dt><dd>How often each Justice since 1953 voted for the defendant, grouped by appointing President, showing the Court's shift after 1968.</dd></div>
</dl>"""),
],
"lectures": [
 dict(k="class-1", t="Class 1: Incorporation", m="Sept 9, 2026", s="Selective incorporation of the Bill of Rights, from <i>Powell</i> and <i>Palko</i> to the Warren Court.", src="Class notes 260909", line=L, html="""
<h4>Key points</h4>
<ul>
<li>Before the Warren Court, the Bill of Rights restrained only the federal government. The question is which guarantees the Fourteenth Amendment's Due Process Clause applies to the states.</li>
<li><i>Powell</i> was the first time the Court intervened in state criminal procedure: the right to be heard includes the right to be heard by counsel.</li>
<li><i>Palko</i>: Cardozo asked whether the procedure is so shocking that our polity will not endure it. Not every guarantee applies to the states. Palko's lawyer argued for total incorporation.</li>
<li>Justice Black later championed total incorporation (from <i>Adamson</i>). Charles Fairman's 1949 article argued Black was wrong about the history.</li>
<li>Selective incorporation (Brennan) won: nearly every guarantee now applies, except the grand jury and the civil jury.</li>
<li>The Warren Court's defendant-friendly majority acted while crime rates rose through the 1960s. After 1968 the Court grew more conservative.</li>
</ul>
<h4>Cases</h4><p><i>Powell</i> · <i>Palko</i> · <i>Adamson</i> · <i>Benton</i></p>"""),
],
"problems": [],
}

OVERVIEW = """
<p class="ov-lede">The course is about the rules that govern a criminal case from arrest to final judgment. Most of those rules come from the Bill of Rights, which originally bound only the federal government. This introduction asks how, and how far, those guarantees came to bind the states, where most prosecutions happen.</p>
<div class="ov-grid">
  <section>
    <h4>What the unit covers</h4>
    <ul>
      <li><b>Three approaches.</b> Fundamental fairness asks, case by case, whether a state procedure offends principles \"implicit in the concept of ordered liberty\" (<i>Palko</i>). Total incorporation would apply the whole Bill of Rights to the states. Selective incorporation applies each fundamental guarantee in full, with the same content as against the federal government.</li>
      <li><b>From <i>Powell</i> to <i>Timbs</i>.</b> <i>Powell</i> (1932) required counsel in a capital case under fundamental fairness. The Warren Court incorporated almost every guarantee in the 1960s, overruling <i>Palko</i> in <i>Benton</i> (1969). <i>Timbs</i> (2019) incorporated the Excessive Fines Clause.</li>
      <li><b>The Privileges or Immunities road not taken.</b> <i>The Slaughterhouse Cases</i> (1873) left incorporation to the Due Process Clause.</li>
      <li><b>The \"first\" revolution.</b> Long before the Warren Court, procedural requirements became personal rights that defendants could waive or trade, which made modern plea bargaining possible.</li>
    </ul>
  </section>
  <section>
    <h4>Why it matters for the rest of the course</h4>
    <ul>
      <li>Every later unit asks whether a federal rule also binds the states. The grand jury (Unit 2) is the main guarantee never incorporated.</li>
      <li>Incorporated rights apply \"jot for jot,\" so a holding about federal jury size or unanimity also binds the states (Unit 4: <i>Ramos</i>).</li>
      <li>Waivable rights underlie self-representation (Unit 3), jury waiver (Unit 4) and guilty pleas (Unit 6).</li>
    </ul>
  </section>
</div>
<p class="ov-lines"><span class="ov-label">Synthesis</span><a class="goto" href="#intro-l1">Which Bill of Rights guarantees bind the states?</a></p>
"""

# Basis notes corrected by the provenance review (Dec 2026)
B['timbs']["basis"] = 'Written from the packet text (Introduction pp. 13–19). The case citation, the vote, the historical reasoning, Indiana\'s in rem argument, the <i>Austin</i> point and the later history come from general knowledge, because the packet omits those parts of the opinion.<span class="gk" tabindex="0" title="Not in the course materials (general knowledge). The basis note misdescribes its source. The case number, &#x27;unanimous&#x27;, Indiana&#x27;s argument, the Magna Carta/Austin reasoning, the forfeiture part of the summary and the remand history all come from outside the packet.">Outside the materials</span>'
