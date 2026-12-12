"""Write the one-sentence rules on the main-case Synthesis cards to work/v2/card_rules.json.

Each rule restates the holding already given in that card's Materials summary (work/v2/summary_<unit>.json), which
was written from the packets and class notes and checked; the rule adds no fact the summary lacks. Each record keeps
`from`, the summary it was taken from, so its sources can be traced.

Usage: python3 -I work/v2/card_rules.py work/v2
"""
import json
import os
import sys

# card key: (rule, summary item key)
RULES = {
    # Introduction
    "powell": ("In a capital case, due process requires the court to appoint counsel, in time to prepare, for a "
               "defendant who can neither hire a lawyer nor defend himself.", "powell"),
    "palko": ("Due process binds the states only to rights \"implicit in the concept of ordered liberty,\" not to "
              "every guarantee in the first eight amendments.", "palko"),
    # Unit 1
    "stack": ("Bail set higher than needed to assure the particular defendant's return to court is \"excessive\" "
              "under the Eighth Amendment.", "stack"),
    "bandy": ("Justice Douglas, sitting alone, asked whether a poor person may be jailed when a rich one would go "
              "free, but denied release.", "bandy"),
    "salerno": ("Detention before trial for dangerousness, proved by clear and convincing evidence, is regulation, "
                "not punishment, and the Excessive Bail Clause does not limit bail to concerns about flight.",
                "salerno"),
    # Unit 2
    "batchelder": ("When conduct violates two statutes, the prosecutor may charge under either, as long as the choice "
                   "does not discriminate against a class of defendants.", "batchelder"),
    "armstrong": ("To get discovery on a selective prosecution claim, a defendant must show some evidence that "
                  "similarly situated people of other races were not prosecuted.", "armstrong"),
    "united-states-v-calandra": ("The exclusionary rule does not apply before the grand jury.", "calandra-note"),
    "williams": ("A court may not dismiss an indictment because the prosecutor withheld evidence pointing toward "
                 "innocence from the grand jury.", "williams"),
    "nova-scotia": ("Before trial, a grand jury error requires dismissal only if it substantially influenced the "
                    "decision to charge, or leaves grave doubt about it.", "nova-scotia"),
    "mechanik": ("After a guilty verdict, a grand jury error is harmless, because the verdict shows there was "
                 "probable cause to charge.", "mechanik"),
    "russell": ("An indictment that does not name the subject under inquiry is invalid, and a bill of particulars "
                "cannot save it; the professor treats this as limited to its facts.", "russell"),
    "resendiz": ("An indictment for attempt need not allege a specific act, because the word \"attempt\" covers "
                 "both intent and such an act.", "resendiz"),
    "stirone": ("A trial that lets the jury convict on a basis the grand jury never charged is a constructive "
                "amendment, which requires reversal.", "stirone"),
    "zafiro": ("Codefendants' conflicting defenses do not by themselves require separate trials; severance is needed "
               "only for a serious risk to a specific trial right or a reliable verdict.", "zafiro"),
    "bruton": ("Admitting a non-testifying codefendant's confession that names the defendant violates the right to "
               "cross-examine, even with a limiting instruction.", "bruton"),
    "gray": ("An obvious redaction, such as \"deleted\" in place of the defendant's name, is treated like the named "
             "confession in <i>Bruton</i>.", "gray"),
    "samia": ("A confession altered so it does not directly name the defendant, given with a limiting instruction, "
              "does not violate the right to cross-examine.", "samia"),
    "cabrales": ("Venue lies where the act the statute forbids took place, so money laundering is tried where the "
                 "financial transactions happened.", "cabrales"),
    "rodriguez-moreno": ("Venue for a gun crime tied to a kidnapping lies in any district the kidnapping passed "
                         "through.", "rodriguez-moreno"),
    "abouammo": ("Falsifying a document to obstruct an investigation is tried only where the falsification "
                 "happened.", "abouammo"),
    # Unit 3
    "betts": ("States must appoint counsel only when \"special circumstances\" would make a trial without one "
              "fundamentally unfair.", "betts"),
    "gideon": ("A state must provide a lawyer to every felony defendant too poor to hire one.", "gideon"),
    "douglas": ("Under equal protection, a state must provide counsel for an indigent defendant's first appeal as "
                "of right.", "douglas"),
    "scott": ("An indigent misdemeanor defendant gets appointed counsel only if actually sentenced to jail, not "
              "merely because jail is authorized.", "scott"),
    "faretta": ("A defendant may conduct his own defense if he knowingly and intelligently gives up counsel, and he "
                "should be warned of the dangers.", "faretta"),
    "strickland": ("Ineffective assistance requires deficient performance and prejudice, meaning a reasonable "
                   "probability of a different result, which is less than \"more likely than not.\"", "strickland"),
    "hinton": ("A lawyer's ignorance of a basic point of law, such as wrongly believing expert funding was capped, "
               "is deficient performance.", "hinton"),
    "muniz": ("Even a sleeping lawyer brings no relief without prejudice, which overwhelming evidence rules out.",
              "muniz"),
    "mccoy": ("The defendant decides the objective of the defense, so counsel may not admit guilt over the "
              "defendant's express objection.", "mccoy"),
    # Unit 4
    "jencks": ("The defense may inspect a government witness's earlier reports about the events in his testimony "
               "without first showing a conflict.", "jencks"),
    "brady": ("Suppressing evidence favorable to the accused violates due process when it is material to guilt or "
              "punishment, whatever the prosecutor's good or bad faith.", "brady"),
    "giglio": ("Impeachment evidence, such as a promise to a key witness, falls under the disclosure duty, and one "
               "prosecutor's promise binds the whole office.", "giglio"),
    "bagley": ("Evidence is material only if there is a reasonable probability that disclosure would have changed "
               "the result.", "bagley"),
    "kyles": ("Withheld evidence is judged as a whole, and the prosecutor must learn of favorable evidence known to "
              "the police.", "kyles"),
    "youngblood": ("Failing to preserve potentially useful evidence violates due process only if the police acted in "
                   "bad faith.", "youngblood"),
    "klopfer": ("The Sixth Amendment right to a speedy trial applies to the states, so a state may not shelve a "
                "charge indefinitely.", "klopfer"),
    "barker": ("A speedy-trial claim is judged by balancing the length of the delay, the reason for it, whether the "
               "defendant asserted the right, and prejudice.", "barker"),
    "baldwin": ("A jury is required for any offense punishable by more than six months in prison, judged by the "
                "authorized maximum.", "baldwin"),
    "lewis-v-united-states": ("Petty offenses charged together are not added up, so there is no jury right even "
                              "if the combined sentence could exceed six months.", "blanton-lewis-note"),
    "ramos": ("A conviction for a serious offense requires a unanimous jury, in state and federal trials alike.",
              "ramos"),
    "singer": ("A federal defendant has no right to a bench trial, so waiving a jury needs the government's consent "
               "and the court's approval.", "singer"),
    "swain": ("Proving discriminatory peremptory challenges required a pattern of strikes across many cases, not "
              "just one trial.", "swain"),
    "batson": ("A defendant may prove discriminatory peremptory challenges from his own trial, through a three-step "
               "test.", "batson"),
    "almendarez-torres-v-united-states": ("A prior conviction that raises the maximum sentence is a sentencing "
                                          "factor for the judge, not an element of the crime.", "mcmillan-at-note"),
    "apprendi": ("Other than a prior conviction, any fact that raises the penalty beyond the statutory maximum must "
                 "be found by a jury beyond a reasonable doubt.", "apprendi"),
    "ring-v-arizona": ("Facts needed for a death sentence must be found by a jury, because the maximum is what the "
                       "verdict alone allows.", "ring-note"),
    "blakely": ("The relevant maximum is the most a judge may impose on the facts found by the jury or admitted by "
                "the defendant.", "blakely"),
    "oregon-v-ice": ("A judge, not a jury, may find the facts that permit consecutive sentences.", "ice-su-note"),
    "alleyne": ("Any fact that raises a mandatory minimum sentence must be found by a jury beyond a reasonable "
                "doubt.", "alleyne"),
    # Unit 5
    "u5-united-states-v-booker": ("The Sentencing Guidelines are advisory, but judges must still calculate the "
                                  "range first, so it anchors the sentence.", "booker-remedy-note"),
    "harmelin": ("Mandatory life without parole for possessing 672 grams of cocaine is not cruel and unusual; only "
                 "\"grossly disproportionate\" sentences are barred.", "harmelin"),
    # Unit 6
    "alford": ("A judge may accept a guilty plea from a defendant who denies guilt, if the plea is voluntary and "
               "intelligent and the record shows strong evidence of guilt.", "alford"),
    "united-states-v-jackson": ("A death penalty available only after a jury trial needlessly penalizes the right "
                                "to a jury, and is invalid.", "jackson-brady"),
    "pearce": ("Due process forbids a harsher sentence after retrial to punish a successful appeal, unless it rests "
               "on the defendant's later conduct.", "pearce"),
    "bordenkircher": ("A prosecutor may threaten a harsher charge if the defendant refuses a plea offer, because "
                      "the defendant is free to accept or reject it.", "bordenkircher"),
    "santobello": ("A prosecutor's promise that induced a guilty plea must be kept, even if broken by mistake.",
                   "santobello"),
    "ruiz": ("The Constitution does not require disclosing impeachment information before a guilty plea.", "ruiz"),
    "padilla-v-kentucky": ("Counsel must give correct advice when a plea clearly leads to deportation, and must "
                           "warn of the risk when the law is unclear.", "padilla"),
    "frye": ("Failing to pass on a formal plea offer is ineffective assistance of counsel.", "frye"),
    # Unit 7
    "somerville": ("A mistrial to cure a legal defect that would doom any conviction meets manifest necessity, so "
                   "retrial is allowed.", "somerville"),
    "washington": ("A trial judge's finding that a remark may have biased the jury deserves great deference, so "
                   "retrial after the mistrial is allowed.", "washington"),
    "allen": ("A judge may urge jurors who cannot agree to weigh each other's views, but may not coerce a verdict.",
              "allen"),
    "kennedy": ("After a mistrial the defendant requested, retrial is barred only if the prosecutor intended to "
                "provoke that request.", "kennedy"),
    "fong-foo": ("An acquittal is final, even if egregiously wrong.", "fong-foo"),
    "united-states-v-wilson": ("The government may appeal an acquittal entered after a guilty verdict, because "
                               "winning would only reinstate the verdict.", "wilson-note"),
    "united-states-v-ball": ("A defendant whose conviction is reversed for an error at trial may be tried again.",
                             "ball-burks-lockhart"),
    "burks-v-united-states": ("A reversal because the evidence was insufficient counts as an acquittal, so retrial "
                              "is barred.", "ball-burks-lockhart"),
    # Unit 8
    "kotteakos-v-united-states": ("An error that is not constitutional is harmless if it did not substantially "
                                  "sway the verdict.", "kotteakos-note"),
    "chapman": ("A constitutional error is harmless only if the government proves beyond a reasonable doubt that it "
                "did not contribute to the verdict.", "chapman"),
    "neder": ("Leaving an element out of the jury instructions gets harmless-error review, not automatic reversal.",
              "neder"),
    "hunter-2026": ("An appeal waiver cannot be enforced when enforcing it would cause a miscarriage of justice.",
                    "hunter-2026"),
}


def main(folder):
    tiers = json.load(open(os.path.join(folder, "tiers.json"), encoding="utf-8"))
    main_keys = {k for k, r in tiers.items() if r["tier"] == "main"}
    missing = sorted(main_keys - set(RULES))
    extra = sorted(set(RULES) - main_keys)
    if missing or extra:
        sys.exit("missing %s / not main %s" % (missing, extra))
    out = {k: {"rule": r, "from": src} for k, (r, src) in RULES.items()}
    json.dump(out, open(os.path.join(folder, "card_rules.json"), "w", encoding="utf-8"), indent=1, ensure_ascii=False)
    print("wrote", len(out), "card rules")


if __name__ == "__main__":
    main(sys.argv[1])
