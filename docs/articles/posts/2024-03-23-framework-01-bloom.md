---
date: 2024-03-23
slug: 2024-03-23-framework-01-bloom
description: "How sage-on-a-stage teaching fails learners, and how we can do better"
tags:
  - teaching
  - learning science
  - mastery-based learning
---

# 1. Bloom's 2 sigma problem

How sage-on-a-stage teaching fails learners, and how we can do better
{ .lead }

<!-- more -->

!!! info ""

    This is part 1 of a multi-part series in which I outline a framework for
    teaching code. The full table of contents can be found
    [here](2024-03-23-framework-00-toc.md)

We're going to start off with a bit of stats. Brace for impact:

> Bloom's 2 sigma problem refers to the educational phenomenon that the average
> student tutored one-to-one using mastery learning techniques performed two
> standard deviations better than students educated in a classroom environment -
> [Wikipedia](https://en.wikipedia.org/wiki/Bloom's_2_sigma_problem)

A picture is worth a thousand words. So, I drew one for you:

<figure class="drawing" style="max-width: 560px">
<svg viewBox="0 0 490 250" role="img" aria-label="A bell curve. Most learners have average capability, and few have very low or very high capability" fill="none" stroke="currentColor">
<path class="area" d="M93.4 210.1L99.9 208.7L106.4 207.0L113.0 204.8L119.5 202.1L126.0 198.7L132.5 194.7L139.1 189.9L145.6 184.3L152.1 177.9L158.6 170.6L165.2 162.5L171.7 153.7L178.2 144.2L184.8 134.3L191.3 124.2L197.8 114.0L204.3 104.0L210.8 94.6L217.4 85.9L223.9 78.4L230.4 72.3L237.0 67.7L243.5 64.9L250.0 64.0L256.5 64.9L263.0 67.7L269.6 72.3L276.1 78.4L282.6 85.9L289.1 94.6L295.7 104.0L302.2 114.0L308.7 124.2L315.2 134.3L321.8 144.2L328.3 153.7L334.8 162.5L341.4 170.6L347.9 177.9L354.4 184.3L360.9 189.9L367.4 194.7L374.0 198.7L380.5 202.1L387.0 204.8L393.6 207.0L400.1 208.7L406.6 210.1V220H93.4Z"/>
<path class="curve" d="M93.4 210.1L99.9 208.7L106.4 207.0L113.0 204.8L119.5 202.1L126.0 198.7L132.5 194.7L139.1 189.9L145.6 184.3L152.1 177.9L158.6 170.6L165.2 162.5L171.7 153.7L178.2 144.2L184.8 134.3L191.3 124.2L197.8 114.0L204.3 104.0L210.8 94.6L217.4 85.9L223.9 78.4L230.4 72.3L237.0 67.7L243.5 64.9L250.0 64.0L256.5 64.9L263.0 67.7L269.6 72.3L276.1 78.4L282.6 85.9L289.1 94.6L295.7 104.0L302.2 114.0L308.7 124.2L315.2 134.3L321.8 144.2L328.3 153.7L334.8 162.5L341.4 170.6L347.9 177.9L354.4 184.3L360.9 189.9L367.4 194.7L374.0 198.7L380.5 202.1L387.0 204.8L393.6 207.0L400.1 208.7L406.6 210.1"/>
<path class="axis" d="M50 240V24M43 34L50 22L57 34M34 220H470M460 213L472 220L460 227"/>
<text x="26" y="125" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 26 125)"># Learners</text>
<text x="470" y="242" text-anchor="end" fill="currentColor" stroke="none">Capability</text>
</svg>
</figure>

Let's say you have a perfectly normal classroom full of perfectly normal students - butts in chairs. And you have a perfectly normal teacher doing perfectly normal information-transfer type teaching.

You'll have a bunch of learners who are capable of moving at different paces. Some learners will be capable of moving quickly through the coursework, and some will not be. This can be for a variety of reasons, not just because of differences in aptitude.

Now, if the course difficulty and pace was tuned so that it perfectly matched the capabilities of the average student, then half the learners would pass the course and half the learners would fail.

<figure class="drawing" style="max-width: 560px">
<svg viewBox="0 0 490 310" role="img" aria-label="The same bell curve split at the average. 50% of learners fail and 50% pass" fill="none" stroke="currentColor">
<path class="area fail" d="M93.4 210.1L99.9 208.7L106.4 207.0L113.0 204.8L119.5 202.1L126.0 198.7L132.5 194.7L139.1 189.9L145.6 184.3L152.1 177.9L158.6 170.6L165.2 162.5L171.7 153.7L178.2 144.2L184.8 134.3L191.3 124.2L197.8 114.0L204.3 104.0L210.8 94.6L217.4 85.9L223.9 78.4L230.4 72.3L237.0 67.7L243.5 64.9L250.0 64.0V220H93.4Z"/>
<path class="area" d="M250.0 64.0L253.3 64.2L256.5 64.9L259.8 66.1L263.1 67.7L266.3 69.8L269.6 72.3L272.8 75.2L276.1 78.4L279.4 82.0L282.6 85.9L285.9 90.1L289.1 94.6L292.4 99.2L295.7 104.0L298.9 108.9L302.2 114.0L305.5 119.0L308.7 124.2L312.0 129.3L315.2 134.3L318.5 139.3L321.8 144.2L325.0 149.0L328.3 153.7L331.6 158.2L334.8 162.5L338.1 166.7L341.4 170.6L344.6 174.3L347.9 177.9L351.1 181.2L354.4 184.3L357.7 187.2L360.9 189.9L364.2 192.4L367.4 194.7L370.7 196.8L374.0 198.7L377.2 200.5L380.5 202.1L383.8 203.5L387.0 204.8L390.3 206.0L393.6 207.0L396.8 207.9L400.1 208.7L403.3 209.4L406.6 210.1V220H250.0Z"/>
<path class="curve" d="M93.4 210.1L99.9 208.7L106.4 207.0L113.0 204.8L119.5 202.1L126.0 198.7L132.5 194.7L139.1 189.9L145.6 184.3L152.1 177.9L158.6 170.6L165.2 162.5L171.7 153.7L178.2 144.2L184.8 134.3L191.3 124.2L197.8 114.0L204.3 104.0L210.8 94.6L217.4 85.9L223.9 78.4L230.4 72.3L237.0 67.7L243.5 64.9L250.0 64.0L256.5 64.9L263.0 67.7L269.6 72.3L276.1 78.4L282.6 85.9L289.1 94.6L295.7 104.0L302.2 114.0L308.7 124.2L315.2 134.3L321.8 144.2L328.3 153.7L334.8 162.5L341.4 170.6L347.9 177.9L354.4 184.3L360.9 189.9L367.4 194.7L374.0 198.7L380.5 202.1L387.0 204.8L393.6 207.0L400.1 208.7L406.6 210.1"/>
<path class="axis" d="M50 240V24M43 34L50 22L57 34M34 220H470M460 213L472 220L460 227"/>
<text x="26" y="125" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 26 125)"># Learners</text>
<text x="470" y="242" text-anchor="end" fill="currentColor" stroke="none">Capability</text>
<path class="cut" d="M250.0 40V285"/>
<path class="range fail" d="M83.4 262H244.0"/>
<path class="range" d="M256.0 262H406.6"/>
<text x="164" y="288" text-anchor="middle" fill="currentColor" stroke="none" class="fail strong">50% fail</text>
<text x="328" y="288" text-anchor="middle" fill="currentColor" stroke="none" class="pass strong">50% pass</text>
</svg>
</figure>

What bloom's 2 sigma problem says is that if you teach the same content to the same people and change the delivery mechanism to one-on-one tutoring, using mastery-based techniques then the pass rate will be more like this:

<figure class="drawing" style="max-width: 560px">
<svg viewBox="0 0 490 310" role="img" aria-label="The same bell curve split near its left end. About 3% of learners fail and about 97% pass" fill="none" stroke="currentColor">
<path class="area fail" d="M93.4 210.1L95.4 209.7L97.4 209.3L99.3 208.9L101.3 208.4L103.3 207.9L105.3 207.3L107.3 206.7L109.3 206.1L111.2 205.4L113.2 204.7L115.2 203.9L117.2 203.1L119.2 202.2L121.1 201.3L123.1 200.3L125.1 199.2L127.1 198.1L129.1 196.9L131.1 195.7L133.0 194.4L135.0 193.0L137.0 191.5L139.0 190.0L141.0 188.4V220H93.4Z"/>
<path class="area" d="M141.0 188.4L146.5 183.5L152.0 178.0L157.6 171.9L163.1 165.2L168.6 157.9L174.2 150.2L179.7 142.0L185.2 133.6L190.8 125.0L196.3 116.3L201.8 107.7L207.4 99.5L212.9 91.7L218.4 84.6L224.0 78.4L229.5 73.1L235.0 68.9L240.6 66.0L246.1 64.3L251.6 64.1L257.2 65.1L262.7 67.6L268.2 71.2L273.8 76.1L279.3 82.0L284.8 88.8L290.4 96.3L295.9 104.4L301.5 112.8L307.0 121.4L312.5 130.1L318.1 138.6L323.6 146.9L329.1 154.8L334.7 162.3L340.2 169.2L345.7 175.6L351.3 181.3L356.8 186.5L362.3 191.0L367.9 195.0L373.4 198.4L378.9 201.3L384.5 203.8L390.0 205.9L395.5 207.6L401.1 209.0L406.6 210.1V220H141.0Z"/>
<path class="curve" d="M93.4 210.1L99.9 208.7L106.4 207.0L113.0 204.8L119.5 202.1L126.0 198.7L132.5 194.7L139.1 189.9L145.6 184.3L152.1 177.9L158.6 170.6L165.2 162.5L171.7 153.7L178.2 144.2L184.8 134.3L191.3 124.2L197.8 114.0L204.3 104.0L210.8 94.6L217.4 85.9L223.9 78.4L230.4 72.3L237.0 67.7L243.5 64.9L250.0 64.0L256.5 64.9L263.0 67.7L269.6 72.3L276.1 78.4L282.6 85.9L289.1 94.6L295.7 104.0L302.2 114.0L308.7 124.2L315.2 134.3L321.8 144.2L328.3 153.7L334.8 162.5L341.4 170.6L347.9 177.9L354.4 184.3L360.9 189.9L367.4 194.7L374.0 198.7L380.5 202.1L387.0 204.8L393.6 207.0L400.1 208.7L406.6 210.1"/>
<path class="axis" d="M50 240V24M43 34L50 22L57 34M34 220H470M460 213L472 220L460 227"/>
<text x="26" y="125" text-anchor="middle" fill="currentColor" stroke="none" transform="rotate(-90 26 125)"># Learners</text>
<text x="470" y="242" text-anchor="end" fill="currentColor" stroke="none">Capability</text>
<path class="cut" d="M141.0 40V285"/>
<path class="range fail" d="M83.4 262H135.0"/>
<path class="range" d="M147.0 262H406.6"/>
<text x="133" y="288" text-anchor="end" fill="currentColor" stroke="none" class="fail strong">~3% fail</text>
<text x="274" y="288" text-anchor="middle" fill="currentColor" stroke="none" class="pass strong">~97% pass</text>
</svg>
</figure>

So we can change the success rate of learners dramatically by changing the delivery mechanism of the course. This does not mean lowering the standards of the course and giving everyone a participation award. This means maintaining quality and changing how instruction is given.

## What dark magic is this?

This seems magical. How does it work?

There are 2 things Bloom refers to:

- Mastery-based learning techniques
- one-on-one tutoring

I'll dig into both of these next.

## Mastery-based learning

If you have been following me for a while, you'll know that [Mastery-based learning (MBL)](2024-01-20-first-principles-mastery-based-learning.md) makes my heart go boom.

The TLDR goes a little something like this:

1. Learners learn a thing
2. Learners get assessed on that thing
3. If a learner fails the thing-assessment then they get support on that thing until they nail it
4. If a learner passes the thing-assessment, they move on to the next thing

``` mermaid
flowchart LR
  accTitle: Mastery-based learning. A learner moves on once they show mastery, and gets extra support until then
  task[Learning task] --> check{Learner has mastery?}
  check -->|Yes| next["Next learning task<br/>or<br/>Enrichment activity"]
  check -->|No| support[Extra support]
  support --> task
```

So this means that if a learner is able to move quickly through a syllabus, they can just do that, and if learners need more support, they are not forced to move forward before they are ready to do so.

Now, we know that skills build on top of other skills.

Let's say, for example, that a learner is tasked with writing a recursive function that scans through a directory hierarchy in order to find pictures of adorable kittens.

In order to get that task right the learner would need to know about kittens. And also recursion, and the filesystem. To understand recursion they would need to understand functions and arguments, therefore variables. It would also be useful to know about loops.

To access the filesystem they would need to know about how to import the right functionality.

They would also need to know about if statements...

It goes on and on...

<figure class="drawing" style="max-width: 480px">
<svg viewBox="0 0 424 182" role="img" aria-label="Skills that build on each other. Kitten Locator rests on Recursion and File Systems, which rest on Loops, Functions + parameters and Importing" fill="none" stroke="currentColor">
<rect class="top" x="145" y="4" width="134" height="54" rx="8"/>
<text x="212" y="36" text-anchor="middle" fill="currentColor" stroke="none" class="on-top">Kitten Locator</text>
<rect class="block" x="75" y="64" width="134" height="54" rx="8"/>
<text x="142" y="96" text-anchor="middle" fill="currentColor" stroke="none">Recursion</text>
<rect class="block" x="215" y="64" width="134" height="54" rx="8"/>
<text x="282" y="96" text-anchor="middle" fill="currentColor" stroke="none">File Systems</text>
<rect class="block" x="5" y="124" width="134" height="54" rx="8"/>
<text x="72" y="156" text-anchor="middle" fill="currentColor" stroke="none">Loops</text>
<rect class="block" x="145" y="124" width="134" height="54" rx="8"/>
<text x="212" y="147" text-anchor="middle" fill="currentColor" stroke="none">Functions +</text>
<text x="212" y="165" text-anchor="middle" fill="currentColor" stroke="none">parameters</text>
<rect class="block" x="285" y="124" width="134" height="54" rx="8"/>
<text x="352" y="156" text-anchor="middle" fill="currentColor" stroke="none">Importing</text>
</svg>
</figure>

Now, let's say you have a learner who is struggling to keep up in a cohort-paced course. Let's call her Alice.

If you start by teaching the whole class about loops and then move on to functions before Alice has mastered loops, then move on to importing code before Alice has mastered functions, and so on, then Alice will not master very much at all.

Now, think about how Alice might feel - feelings matter a lot in education.

If you followed a mastery-based structure instead, then Alice would have the chance to master some things. She might still struggle, but she will have the opportunity to stay on task and overcome those struggles. Even if she did not manage to get through everything, she would still have mastered something.

> Mastery-based Learning is about meeting the learner where they are and giving
> them what they need

## One on one tutoring

The other thing that Bloom's 2 sigma problem refers to is one-on-one tutoring. Of course, this is prohibitively expensive to pull off in many situations. But it is still worth looking at.

In a one-on-one tutoring situation:

- the learner is engaged at all times
- the educator is able to pay close attention to the learner and is able to adapt to what the learner needs
- there is more social pressure for the learner to do their part, they cannot hide in the crowd

## But it's hard!

One-to-one tutoring using mastery learning techniques is hard to implement. It's expensive and operationally challenging.

Bloom and others did some work to figure out if there are other ways to get a class of students to perform well. There are other ways. But nothing is quite as effective as meeting the learner where they are and giving them your full attention.

The real trick is in figuring out how to layer different types of teaching interventions, this will be the subject of a future post.

## Want to know more?

Give this a read if you are interested in the finer details:

[The 2 Sigma Problem: The Search for Methods of Group Instruction as Effective as One-to-One Tutoring (original paper)](https://web.mit.edu/5.95/www/readings/bloom-two-sigma.pdf)
