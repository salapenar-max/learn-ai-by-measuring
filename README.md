# Learning AI by measuring what changed

This is a free study guide. It is a way to practice and one program you can run. It is not a model, a certificate, or a ranking of any lab or person.

The companies named below wrote the posts this guide links to. This guide does not speak for them. Their posts stay theirs.

## The rule

Before you change a model or a program, write down one example you will not look at while you work. After the change, run that example. Also run one easy example whose answer you already know.

If the easy example fails, the impressive example does not count. If only the examples you stared at get better, undo the change. Write the misses next to the wins. Four successes and sixteen misses is a result. "It works" is not.

A model agreeing with its own answer is not the measurement. A loss number from a lab, on data you cannot see, is not your score.

## Where the rule comes from

Pedro Domingos, "A Few Useful Things to Know about Machine Learning," Communications of the ACM, 2012, author's copy: <https://homes.cs.washington.edu/~pedrod/papers/cacm12.pdf>

The article is his. These are the lessons this exercise uses, in my words:

- A learner is three choices: how the answer is represented, how a candidate is scored, and how the search moves.
- The goal is to be right on examples the learner did not train on. Doing well on the training examples is easy. Memorize them. The usual beginner mistake is to test on those same examples and believe the result.
- Put some examples aside at the start. Use them at the end. If you use them to tune the learner, they are no longer a test.
- Data alone is not enough. The learner also needs an assumption, such as "nearby examples behave alike" or "the relation is a straight line."
- A learner can be perfect on the training set and no better than a coin toss on new examples, when a simpler learner would have been merely good on both.

The recent lab posts use the same idea at a larger scale. Open the page before you repeat a number. A number you did not open is not yours yet.

- OpenAI, 18 November 2026, <https://openai.com/index/research-acceleration-jagged-frontier/>. From March to October 2026, their estimate of success without a person rose from 23% to 46% on tasks judged to take a person two to four hours, and from 13% to 35% on tasks judged at four to eight hours. In the later window, monitoring a training run succeeded about 79% of the time, launching one about 35%, and writing inference and serving code about 25%. Report a result by kind of task.
- OpenAI, 3 December 2026, <https://openai.com/index/how-we-measure-alignment/>. They describe three kinds of evidence: a fixed test, behavior on real work, and a separate attempt to break the claim. A gain on the fixed test may not show up in use. One failure you found does not tell you how often it happens in use.
- Anthropic, Lance Martin, 28 September 2026, <https://claude.dev/blog/automating-eval-design-and-hillclimbing>. Keep a change when the examples you used and a held-out set both move. If only the first set moves, revert the change. Do not paste failing transcripts into the prompt and call that a fix.
- Anthropic, Mohamed Hegazy, 8 December 2026, <https://claude.dev/blog/our-prs-doubled-every-45-days/>. They grade review by later breakage. Reverts per 1,000 merged changes in the repositories he names fell from 4.9 in June 2026 to 1.6 in October 2026. Billing, user data, security, login, and credentials stay with a person. Count what broke after your change. Leave secrets with a person.
- Anthropic, Jared Kaplan, 4 December 2026, <https://www.anthropic.com/research/measuring-capabilities-pacing-frontier>. Each lab's pretraining loss is on its own data, so the heights are not one ladder. Reinforcement learning can move what a model can do while that loss barely moves. Do not adopt a loss number as your measure of skill.
- Google DeepMind, Oran Kelly, 24 November 2026, <https://blog.google/innovation-and-ai/models-and-research/google-deepmind/humanitys-first-exam/>. Humanity's First Exam uses 544 elementary text and image prompts across 20 capabilities. It asks whether the model gets the easy task right every time, including small variations. One success on a hard task does not cover a miss on an easy one. The technical PDF linked from that post is not summarized here.
- Meta, AIRS-Bench abstract, 10 February 2026, <https://ai.meta.com/research/publications/airs-bench-a-suite-of-tasks-for-frontier-ai-research-science-agents/>. The abstract says agents beat the human state of the art on four of twenty research tasks and missed it on sixteen. The four wins still did not reach the ceiling of those tasks. Write the misses beside the wins. The paper PDF was not used here.
- xAI, 21 September 2026, <https://spacexsi.com/news/grok-4-7>. The post says Grok 4.7 was trained longer on tasks that take many hours, that it is better at checking its own work, and it prints separate scores by kind of work. Take the split by kind of work. A model grading itself is still not your measurement.

Leave their training runs, their spend, and their score tables with them. An aggregator leaderboard is not a result you measured.

## A path that stays small enough to finish

1. Run `line_fit.py` with Python 3. Read the two blocks. The honest block is the result. The peeked block is what it looks like when the held-out point is allowed into the fit.
2. Change the held-out point. On paper, write the honest error you expect. Then run. If you cannot write the error before the run, you are reading the answer off the program.
3. Read Domingos and write, in your own words, the lesson this program already shows. That lesson is generalization.
4. Read the opening of *An Introduction to Statistical Learning* by James, Witten, Hastie, and Tibshirani. The authors' site is <https://www.statlearning.com/>. Keep one example out of every fit you copy from the book.
5. Add NumPy, or a neural-net tutorial you can rerun, only after the steps above. A library does not replace the held-out example.

## The exercise

The training points are `(1, 2)`, `(2, 4)`, `(3, 6)`, and `(4, 8)`. They sit on the line `y = 2x`. The easy check is `x = 0`. That line predicts `0`. Write this down before you fit.

The held-out point is `(5, 11)`. It is off the line on purpose. An honest fit never receives it. The absolute error on that point is `1`.

A peeked fit appends `(5, 11)` to the training points. The held-out error falls from `1` to `2/5`. That looks like an improvement. The training points are no longer exact, and the easy check moves from `0` to `2/5`. The peeked fit is rejected.

This run is the source of the numbers below:

```
honest
slope 2
intercept 0
train_max_abs_error 0
held_out_abs_error 1
easy_check_abs_error 0

peeked
slope 11/5
intercept -2/5
train_max_abs_error 2/5
held_out_abs_error 2/5
easy_check_abs_error 2/5

PASS
```

`PASS` means the honest fit kept the training error and the easy check at `0`, the honest held-out error stayed `1`, and the peeked fit made the held-out error smaller while breaking both the training points and the easy check. If your run prints `FAIL`, the program on your machine is not the program described here.

## How to read a claim

Label the sentence before you use it.

- A count belongs to the sample that was counted. The OpenAI percentages above are that report's estimates, not a law about every task.
- A quote is their sentence. Copy it only when you need their words, and keep it short.
- An opinion stays an opinion until you check it. "The model checks its own work" is their description of a training goal. Your check is still a separate example with an answer you can recompute.
- When two sources disagree, keep only the sentence both pages can carry, or name the population each page actually counted.

## What this guide does not do

It does not train a model for you. It does not rank labs, products, or people. It does not copy a textbook chapter or a lab's training setup. It does not ask you to skip review on secrets, credentials, billing, or someone else's private data.

## License

`line_fit.py` is MIT. See `LICENSE`.

The text of this guide and of `README.zh.md` is shared under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). You may copy it and change it. Say where it came from. The papers and the lab posts remain their authors' work.
