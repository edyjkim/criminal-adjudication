"""Write the short v2 overviews over work/v2/overview_<id>.json. They name only each unit's main cases
(tier "main" in work/v2/tiers.json); other cases are left out.

Every sentence is cut down from the long drafts kept in work/v2/long/, which were checked against the class notes
and packets. Each short bullet records which long bullets it came from, and its sources are the union of theirs.
Questions are taken unchanged from the long drafts, choosing ones that turn on main cases.

Usage: python3 -I work/v2/shorten_overviews.py work/v2
"""
import json
import os
import sys

# unit: (lede, [(head, text, [long covers indexes])], [long question indexes])
SHORT = {
    "intro": (
        "The Introduction asks how the Bill of Rights, which at first limited only the federal government, came to "
        "bind the states. The answer is incorporation: the Supreme Court reads the Fourteenth Amendment's Due Process "
        "Clause to include most of the guarantees in the first eight amendments, though not the grand jury.",
        [("Counsel in a capital case",
          "<i>Powell v. Alabama</i> (1932) held that in a capital case (one where death is a possible sentence), due "
          "process requires the court to appoint counsel, in time to prepare, for a defendant who cannot hire a lawyer "
          "or defend himself.", [0]),
         ("Ordered liberty",
          "<i>Palko v. Connecticut</i> (1937) rejected total incorporation, the view that every guarantee binds the "
          "states. It asked instead whether a state procedure is so shocking that due process forbids it, and held "
          "that a retrial after a state appeal was not. The Court later moved to selective incorporation, which "
          "applies almost every guarantee to the states in full.", [1, 2])],
        [1, 2, 3]),
    "u1": (
        "Unit 1 covers the bail decision: whether a defendant is released before trial, and on what terms. The class "
        "contrasted <i>Stack v. Boyle</i>'s rule that bail only assures return to court with <i>United States v. "
        "Salerno</i>'s approval of detaining dangerous defendants, and kept asking how wealth affects release.",
        [("Bail's purpose",
          "<i>Stack</i> (1951) held that bail set higher than needed to assure the defendant's presence at trial is "
          "excessive under the Eighth Amendment. Bail must be set on each defendant's own circumstances.", [1]),
         ("Wealth",
          "In <i>Bandy v. United States</i> (1960), Justice Douglas asked whether a poor person can be kept in jail "
          "when a rich one would go free. He suggested that family ties and long residence can deter flight as well "
          "as the threat of losing money.", [1]),
         ("Preventive detention",
          "<i>Salerno</i> (1987) upheld detention before trial because of dangerousness, which the government must "
          "prove at a hearing by clear and convincing evidence. The Court called it regulation rather than "
          "punishment, and called <i>Stack</i>'s language limiting bail to flight \"far too slender a reed.\" About "
          "76 percent of federal defendants are now detained.", [3, 4])],
        [1, 2, 3]),
    "u2": (
        "Unit 2 is about the prosecutor's decision to charge a crime and the few checks on it. The class kept "
        "returning to how weak those checks are: courts defer to charging choices, selective prosecution claims rarely "
        "succeed, and the grand jury (citizens who decide whether there is enough evidence to charge) has long been "
        "seen as rarely refusing to indict.",
        [("Charging discretion",
          "A prosecutor may charge the harsher of two overlapping statutes, as long as the choice does not "
          "discriminate against a class of defendants (<i>United States v. Batchelder</i>).", [0]),
         ("Selective prosecution",
          "<i>United States v. Armstrong</i> requires discriminatory effect and purpose. Before getting discovery "
          "(access to the government's information), the defendant must show some evidence that similarly situated "
          "people of another race were not prosecuted.", [1]),
         ("Grand jury",
          "The exclusionary rule does not apply before the grand jury (<i>United States v. Calandra</i>), and the "
          "prosecutor need not present evidence of innocence (<i>United States v. Williams</i>). Before trial, an "
          "error requires dismissal only if it substantially influenced the decision to indict (<i>Bank of Nova Scotia "
          "v. United States</i>); after a conviction, it is harmless (<i>United States v. Mechanik</i>).", [2]),
         ("The charge",
          "An indictment that tracks the words of the statute is almost always enough (<i>United States v. "
          "Resendiz-Ponce</i>); the professor treats <i>Russell v. United States</i>, which struck one down, as "
          "limited to its facts. A conviction falls if the trial let the jury convict on a basis the grand jury never "
          "charged (<i>Stirone v. United States</i>).", [3, 4]),
         ("Joint trials",
          "Codefendants blaming each other does not require separate trials (<i>Zafiro v. United States</i>). A "
          "non-testifying codefendant's confession naming the defendant violates the Confrontation Clause (<i>Bruton "
          "v. United States</i>), and replacing the name with \"deleted\" does not cure it (<i>Gray v. Maryland</i>), "
          "but <i>Samia v. United States</i> allowed a confession that referred to \"the other person.\"", [5]),
         ("Venue",
          "Venue, the place of trial, lies where the conduct the statute forbids took place (<i>United States v. "
          "Cabrales</i>; <i>Abouammo v. United States</i>). <i>United States v. Rodriguez-Moreno</i> allowed a gun "
          "charge tied to a kidnapping to be tried in a district the kidnapping passed through.", [6])],
        [0, 3, 4]),
    "u3": (
        "Unit 3 covers the right to counsel: when the state must pay for a lawyer, when a defendant may refuse one, "
        "and when a lawyer's work is so poor that a conviction cannot stand. The class kept asking how far cost shapes "
        "where the Court draws these lines.",
        [("Appointed counsel",
          "<i>Gideon v. Wainwright</i> (1963) overruled <i>Betts v. Brady</i> and required counsel for every indigent "
          "felony defendant. <i>Douglas v. California</i> extended the right to a first appeal as of right.", [0, 1]),
         ("Misdemeanors",
          "Under <i>Scott v. Illinois</i>, an indigent misdemeanor defendant gets a lawyer only if actually sentenced "
          "to jail, a rule the professor called backward-looking.", [2]),
         ("Self-representation",
          "<i>Faretta v. California</i> lets a defendant represent himself after knowingly and intelligently giving "
          "up counsel.", [3]),
         ("Effective assistance",
          "<i>Strickland v. Washington</i> requires deficient performance and prejudice, meaning a reasonable "
          "probability of a different result. In <i>Hinton v. Alabama</i>, keeping an inadequate expert because of a "
          "mistaken belief about a $1,000 funding cap was deficient; in <i>Muniz v. Smith</i>, a lawyer slept during "
          "cross-examination, yet the defendant lost because the evidence was overwhelming.", [4]),
         ("Client control",
          "Under <i>McCoy v. Louisiana</i>, the defendant decides the objective of the defense, so counsel may not "
          "concede guilt over his objection.", [5])],
        [0, 1, 4]),
    "u4": (
        "Unit 4 covers the defendant's rights before and at trial: disclosure of evidence, a speedy trial, the jury, "
        "and proof beyond a reasonable doubt. Two questions recur: how a right's remedy shapes the right, and which "
        "facts a jury rather than a judge must find.",
        [("Discovery",
          "<i>Jencks v. United States</i> let the defense inspect a government witness's earlier reports about the "
          "events in his testimony without first showing that they conflict with it.", [0]),
         ("Brady",
          "<i>Brady v. Maryland</i> requires the prosecution to disclose favorable evidence that is material, "
          "including impeachment evidence (<i>Giglio v. United States</i>) and evidence known to the police (<i>Kyles "
          "v. Whitley</i>). Evidence is material if there is a reasonable probability it would have changed the result "
          "(<i>United States v. Bagley</i>). For evidence the police failed to preserve, the defendant must show bad "
          "faith (<i>Arizona v. Youngblood</i>).", [1]),
         ("Speedy trial",
          "<i>Klopfer v. North Carolina</i> made the speedy-trial right binding on the states. <i>Barker v. Wingo</i> "
          "balances four factors: the length of the delay, the reason for it, whether the defendant asserted the "
          "right, and prejudice.", [2]),
         ("The jury",
          "A jury is required for crimes punishable by more than six months (<i>Baldwin v. New York</i>), and petty "
          "offenses charged together are not added up (<i>Lewis v. United States</i>). Verdicts must be unanimous "
          "(<i>Ramos v. Louisiana</i>), and a federal defendant cannot waive a jury without the government's consent "
          "(<i>Singer v. United States</i>).", [3, 4]),
         ("Jury selection",
          "<i>Batson v. Kentucky</i> replaced <i>Swain v. Alabama</i>, which demanded proof of a pattern across many "
          "cases, with a three-step test for race-based peremptory challenges (strikes made without a stated "
          "reason).", [5]),
         ("The Apprendi line",
          "Under <i>Apprendi v. New Jersey</i>, any fact that raises the maximum sentence, other than a prior "
          "conviction (<i>Almendarez-Torres v. United States</i>), must be found by a jury beyond a reasonable doubt. "
          "<i>Ring v. Arizona</i> and <i>Blakely v. Washington</i> measure that maximum by the facts in the verdict "
          "alone, <i>Alleyne v. United States</i> extends the rule to mandatory minimums, and <i>Oregon v. Ice</i> "
          "lets a judge find the facts for consecutive sentences.", [6])],
        [0, 1, 4]),
    "u5": (
        "Unit 5 asks how a judge chooses a sentence and who controls that choice. The course traced a swing from broad "
        "discretion, to binding Sentencing Guidelines, to advisory Guidelines after <i>United States v. Booker</i>.",
        [("How the Guidelines work",
          "Wide discretion made outcomes depend on the judge, so the Guidelines set a range from an offense level (the "
          "seriousness of the crime) and a criminal history category (the defendant's record). In fraud cases the "
          "range turns mainly on the amount of loss, which the professor called a poor measure of blame.", [1]),
         ("Advisory Guidelines",
          "<i>Booker</i>'s remedial opinion struck the provisions that made the Guidelines binding. Judges must still "
          "calculate the range, finding facts by a preponderance of the evidence (more likely than not), so the range "
          "still anchors the sentence.", [1, 2]),
         ("Compassionate release",
          "The First Step Act of 2018 lets a prisoner ask the court directly, after first asking the warden, to cut a "
          "prison term for \"extraordinary and compelling reasons\" such as terminal illness.", [4]),
         ("Eighth Amendment",
          "<i>Harmelin v. Michigan</i> upheld mandatory life without parole for a first offender. Only a narrow rule "
          "against \"grossly disproportionate\" prison sentences survives.", [5])],
        [0, 3]),
    "u6": (
        "About 97 percent of criminal cases end in a guilty plea, in which the defendant gives up a trial for a "
        "concession such as a lower charge or sentence. The class kept asking whether offering leniency for a plea "
        "penalizes the right to trial, and the professor's answer was that <i>Bordenkircher v. Hayes</i> effectively "
        "shielded plea bargaining from challenge.",
        [("A valid plea",
          "<i>North Carolina v. Alford</i> allows a judge to accept a guilty plea from a defendant who denies guilt, "
          "if the plea is voluntary and intelligent and the record shows strong evidence of guilt. Rule 11 requires "
          "the judge to question the defendant in open court about the rights given up, the charge, the possible "
          "punishment and the facts.", [0]),
         ("Pressure to plead",
          "<i>United States v. Jackson</i> struck down a death penalty provision that deterred defendants from "
          "demanding a jury trial. In <i>Bordenkircher</i>, the prosecutor threatened a charge carrying life if Hayes "
          "went to trial, and the Court found no due process violation because Hayes was free to reject the offer.",
          [1, 3]),
         ("Vindictiveness",
          "<i>North Carolina v. Pearce</i> forbids a harsher sentence after a retrial to punish a defendant for "
          "winning an appeal.", [2]),
         ("Broken promises",
          "Under <i>Santobello v. New York</i>, a prosecutor's promise that induced a plea must be kept, even if it "
          "was broken by mistake.", [4]),
         ("Disclosure and counsel",
          "<i>United States v. Ruiz</i> held that impeachment evidence need not be disclosed before a plea. Counsel "
          "must advise on clear deportation consequences (<i>Padilla v. Kentucky</i>) and must pass on formal plea "
          "offers (<i>Missouri v. Frye</i>).", [5, 6])],
        [0, 2, 3]),
    "u7": (
        "The Double Jeopardy Clause protects a person from being tried twice for the same offense. Class 26 said to "
        "know the recorded video lecture, which covered mistrials, acquittals and reversals on appeal; successive "
        "prosecutions and the other uncovered parts are not tested.",
        [("Mistrial without consent",
          "Retrial is allowed only if there was manifest necessity, a high degree of need to end the trial (<i>Illinois "
          "v. Somerville</i>, <i>Arizona v. Washington</i>). A hung jury is the classic example, and <i>Allen v. "
          "United States</i> approved an instruction urging deadlocked jurors to reconsider.", [1, 2]),
         ("Mistrial at the defendant's request",
          "Retrial is barred only if the prosecutor intended to provoke the mistrial motion (<i>Oregon v. "
          "Kennedy</i>).", [3]),
         ("Acquittals",
          "An acquittal is final even if wrong (<i>Fong Foo v. United States</i>). The government may appeal only "
          "when winning would not require a new trial, as with an acquittal entered after a guilty verdict "
          "(<i>United States v. Wilson</i>).", [4]),
         ("Reversals",
          "A defendant whose conviction is reversed for trial error may be retried (<i>United States v. Ball</i>), but "
          "not after a reversal for insufficient evidence (<i>Burks v. United States</i>).", [5])],
        [1, 2, 4]),
    "u8": (
        "Unit 8 asks what an appeals court does with an error at trial. The answer turns on whether the defense "
        "objected, who bears the burden, and whether the error's effect can be measured.",
        [("Plain error",
          "When the defense did not object, the appeals court reviews only for plain error: the defendant must show an "
          "error that is clear or obvious and that affected the outcome.", [1]),
         ("Harmless error",
          "When the defense did object, the government must show the error was harmless. For errors that are not "
          "constitutional, the note on <i>Kotteakos v. United States</i> asks whether the error substantially swayed "
          "the verdict; <i>Chapman v. California</i> requires proof beyond a reasonable doubt that a constitutional "
          "error did not contribute to it.", [2]),
         ("Leaving out an element",
          "<i>Neder v. United States</i> applies <i>Chapman</i> even when an element was left out of the jury "
          "instructions, and found the error harmless because Neder never contested that element.", [4]),
         ("Structural error",
          "A few errors, such as a defective reasonable-doubt instruction, require automatic reversal with no inquiry "
          "into their effect.", [3]),
         ("Appeal waivers",
          "An appeal waiver in a plea agreement cannot be enforced when enforcing it would leave a miscarriage of "
          "justice (<i>Hunter v. United States</i>).", [6])],
        [2, 3]),
    "u9": (
        "Unit 9 is about habeas corpus, a proceeding in which a prisoner asks a federal court to rule that he is held "
        "in violation of the Constitution or federal law. The professor said habeas would not be on the exam, and the "
        "course ended before the unit was taught.",
        [("Retroactivity",
          "The class touched habeas only where it meets retroactivity. A new rule reaches cases still on direct appeal "
          "(Unit 8) but generally not federal habeas cases, and a state may give a new rule broader effect under its "
          "own law.", [1, 2])],
        [0]),
}


def main(folder):
    for uid, (lede, covers, qidx) in SHORT.items():
        long = json.load(open(os.path.join(folder, "long", "overview_%s.json" % uid), encoding="utf-8"))
        src = long["sources"]

        def merge(keys):
            seen = []
            for k in keys:
                for part in src[k].split("; "):
                    if part not in seen:
                        seen.append(part)
            return "; ".join(seen)

        out = {"id": uid, "lede": lede, "covers": [], "questions": [], "sources": {"lede": src["lede"]}}
        for i, (head, text, from_idx) in enumerate(covers):
            out["covers"].append({"head": head, "text": text})
            out["sources"]["covers.%d" % i] = merge(["covers.%d" % j for j in from_idx])
        for i, j in enumerate(qidx):
            out["questions"].append(long["questions"][j])
            out["sources"]["questions.%d" % i] = src["questions.%d" % j]
        json.dump(out, open(os.path.join(folder, "overview_%s.json" % uid), "w", encoding="utf-8"), indent=1,
                  ensure_ascii=False)
    print("wrote", len(SHORT), "short overviews")


if __name__ == "__main__":
    main(sys.argv[1])
