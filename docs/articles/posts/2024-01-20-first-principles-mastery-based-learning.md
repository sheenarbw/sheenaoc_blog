---
date: 2024-01-21
slug: 2024-01-20-first-principles-mastery-based-learning
description: "In a first principles approach to education system design, mastery-based learning would be among the first of the principles"
tags:
  - mastery-based learning
  - code schools
  - teaching
---

# Applying mastery-based learning in tech-ed

In a first principles approach to education system design, mastery-based learning would be among the first of the principles
{ .lead }

<!-- more -->

The primary mechanism of [Mastery-Based Learning (MBL)](https://en.wikipedia.org/wiki/Mastery_learning) is this: Learners need to demonstrate a certain skill level in a specific learning task before being allowed to move to the next thing. If a learner is struggling with a task, they get additional support. If someone finishes a task early, they are given extra "enrichment" activities to keep them engaged and busy.

``` mermaid
flowchart LR
  accTitle: Mastery-based learning. A learner moves on once they show mastery, and gets extra support until then
  task[Learning task] --> check{Learner has mastery?}
  check -->|Yes| next["Next learning task<br/>or<br/>Enrichment activity"]
  check -->|No| support[Extra support]
  support --> task
```

MBL is very different from how classrooms typically work in traditional education systems: Typically, what happens here is that learners are given the same lessons at the same pace.

``` mermaid
flowchart LR
  accTitle: Cohort-paced learning. Every learner goes from one task straight to the next
  task[Learning task] --> next[Next task]
```

In this article, I'll discuss the benefits and mechanisms of MBL and how MBL can be applied in code schools. Of course, lessons here are also relevant outside of code schools, but code schools are my thang.

## Normal distributions

In a cohort-paced learning environment, education moves at a set pace. Now learner's learning paces tend to follow a normal distribution:

- Some learners are slower than the average pace - many would assume this is because they have lower aptitude, but that's a bit reductionistic. Maybe someone is moving slowly because they have problems at home, health issues, or any number of other things.
- Other learners are capable of moving faster than the average pace. These learners might pursue something constructive in their free time, chill, or get into trouble. Personally, I can say I was bored to tears at school and probably could have benefitted from being pushed to do a bit more
- Then there are the average learners moving at the average pace. If the learning tasks are paced out so that the average learner keeps pace, then these learners will do just fine. But deciding on how quickly people should work and tuning the education tasks and pace to match the pace of any learner or group of learners is non-trivial. The best way to ensure the success of the maximum number of learners is to be conservative about what a course can cover in a period of time. In other words, move slowly. Move slightly slower than the average learner

This is clearly sub-optimal.

On the other hand MBL deals with these groups of learners in a totally different way: The learners who are slower than the rest get the time and the TLC they need to master the material before moving forward, and the speedy folks get to crush it.

If you take away a major reason for failure then fewer people fail.

## Benefits

Studies show that mastery-based learning has a lot of benefits for learners. And if you think about the mechanisms of MBL, then those benefits make intuitive sense.

Why do learners fail at completing courses?

- they don't have enough time to solidify their skills
- they need more tlc than the rest of the group
- they move forward onto more advanced material despite not mastering prerequisite fundamental skills. Advanced knowledge builds upon the basics

MBL solves all of this. In a cohort-paced learning environment, a learner's likelihood of success strongly correlates with the learner's natural pace of learning. MBL breaks this dependency.

Here are a few [reported benefits](https://www.modernclassrooms.org/blog/mastery-based-learning-what-does-the-research-say) of mastery-based learning over more traditional cohort-paced classroom setups, as well as some explanations for them:

- **Learners are often more satisfied with the instruction they receive.** This makes sense because learners would only receive instruction based on what they need and when they need it. They wouldn't be pushed to try to grasp content they aren't ready for, and they wouldn't be forced to accept instruction on things they don't need help with. If they needed extra assistance to move forward then that is what they would get.
- **Learners display aspects of a growth mindset, and an improved academic self-concept.** Learners who are required to master a thing before moving forward learn that they _can_ master things. If a learner is forced to move forward when they are not yet ready, then they get set up to struggle and possibly fail completely at advanced concepts. Of course this is likely to affect their self-concept in a negative way as those needing support are made helpless by the system. [Learned-helplessness is a whole thing](https://study.com/academy/lesson/how-seligmans-learned-helplessness-theory-applies-to-human-depression-and-stress.html).
- **There is a decreased amount of variability between learner outcomes.** This also makes sense if you consider that the slower learners who would usually be forced to keep pace with a larger group would actually be given a chance to make real solid progress. With enough time all learners would achieve mastery of all concepts, assuming that instruction is of a high enough quality, and the learners have enough basic aptitude
- **Learners are more likely to stay _on task_.** This would make sense because there are tangible benefits to staying on task: Once you finish a task, you can move forward. And for those slower learners, they are less likely to give up and do something else because they are given a chance as well
- **Advanced concepts become easier to master** An example from coding is that a person should master variables before they can master function arguments, and they should master function arguments and returns before they can master things like unit testing, recursion or use of existing libraries and frameworks. Advanced knowledge and skill is built upon mastery of fundamental concepts.

In a perfect education system, each learner would be able to move at their optimal pace, and they would get the help they need as they need it. In a perfect world learner achievement would not follow a normal distribution based on how quickly they can work.

Here is what happens if you force all learners to move at the same pace:

<figure class="drawing" style="max-width: 600px">
<svg viewBox="0 0 500 204" role="img" aria-label="Uniform Instruction. Aptitude and achievement both follow the same bell curve" fill="none" stroke="currentColor">
<text x="250" y="24" text-anchor="middle" fill="currentColor" stroke="none" class="strong">Uniform Instruction</text>
<path class="area" d="M14.0 164.6L15.0 164.4L16.0 164.2L17.0 164.0L18.0 163.8L19.0 163.6L20.0 163.3L21.0 163.1L22.0 162.8L23.0 162.5L24.0 162.3L25.0 161.9L26.0 161.6L27.0 161.3L28.0 160.9L29.0 160.5L30.0 160.1L31.0 159.7L32.0 159.3L33.0 158.8L34.0 158.4L35.0 157.9L36.0 157.3L37.0 156.8L38.0 156.2L39.0 155.6L40.0 155.0L41.0 154.3L42.0 153.6L43.0 152.9L44.0 152.2L45.0 151.4L46.0 150.6L47.0 149.8L48.0 149.0L49.0 148.1L50.0 147.2L51.0 146.2L52.0 145.2L53.0 144.2L54.0 143.2L55.0 142.1L56.0 141.0L57.0 139.9L58.0 138.7L59.0 137.5L60.0 136.3L61.0 135.0L62.0 133.7L63.0 132.4L64.0 131.1L65.0 129.7L66.0 128.3L67.0 126.8L68.0 125.3L69.0 123.8L70.0 122.3L71.0 120.8L72.0 119.2L73.0 117.6L74.0 116.0L75.0 114.3L76.0 112.7L77.0 111.0L78.0 109.3L79.0 107.6L80.0 105.9L81.0 104.2L82.0 102.5L83.0 100.7L84.0 99.0L85.0 97.2L86.0 95.5L87.0 93.8L88.0 92.0L89.0 90.3L90.0 88.6L91.0 86.9L92.0 85.2L93.0 83.5L94.0 81.8L95.0 80.2L96.0 78.6L97.0 77.0L98.0 75.4L99.0 73.9L100.0 72.4L101.0 70.9L102.0 69.5L103.0 68.1L104.0 66.8L105.0 65.5L106.0 64.3L107.0 63.1L108.0 61.9L109.0 60.8L110.0 59.8L111.0 58.8L112.0 57.9L113.0 57.1L114.0 56.3L115.0 55.5L116.0 54.9L117.0 54.3L118.0 53.7L119.0 53.3L120.0 52.9L121.0 52.6L122.0 52.3L123.0 52.1L124.0 52.0L125.0 52.0L126.0 52.0L127.0 52.1L128.0 52.3L129.0 52.6L130.0 52.9L131.0 53.3L132.0 53.7L133.0 54.3L134.0 54.9L135.0 55.5L136.0 56.3L137.0 57.1L138.0 57.9L139.0 58.8L140.0 59.8L141.0 60.8L142.0 61.9L143.0 63.1L144.0 64.3L145.0 65.5L146.0 66.8L147.0 68.1L148.0 69.5L149.0 70.9L150.0 72.4L151.0 73.9L152.0 75.4L153.0 77.0L154.0 78.6L155.0 80.2L156.0 81.8L157.0 83.5L158.0 85.2L159.0 86.9L160.0 88.6L161.0 90.3L162.0 92.0L163.0 93.8L164.0 95.5L165.0 97.2L166.0 99.0L167.0 100.7L168.0 102.5L169.0 104.2L170.0 105.9L171.0 107.6L172.0 109.3L173.0 111.0L174.0 112.7L175.0 114.3L176.0 116.0L177.0 117.6L178.0 119.2L179.0 120.8L180.0 122.3L181.0 123.8L182.0 125.3L183.0 126.8L184.0 128.3L185.0 129.7L186.0 131.1L187.0 132.4L188.0 133.7L189.0 135.0L190.0 136.3L191.0 137.5L192.0 138.7L193.0 139.9L194.0 141.0L195.0 142.1L196.0 143.2L197.0 144.2L198.0 145.2L199.0 146.2L200.0 147.2L201.0 148.1L202.0 149.0L203.0 149.8L204.0 150.6L205.0 151.4L206.0 152.2L207.0 152.9L208.0 153.6L209.0 154.3L210.0 155.0L211.0 155.6L212.0 156.2L213.0 156.8L214.0 157.3L215.0 157.9L216.0 158.4L217.0 158.8L218.0 159.3L219.0 159.7L220.0 160.1L221.0 160.5L222.0 160.9L223.0 161.3L224.0 161.6L225.0 161.9L226.0 162.3L227.0 162.5L228.0 162.8L229.0 163.1L230.0 163.3L231.0 163.6L232.0 163.8L233.0 164.0L234.0 164.2L235.0 164.4L236.0 164.6V170H14.0Z"/>
<path class="curve" d="M14.0 164.6L15.0 164.4L16.0 164.2L17.0 164.0L18.0 163.8L19.0 163.6L20.0 163.3L21.0 163.1L22.0 162.8L23.0 162.5L24.0 162.3L25.0 161.9L26.0 161.6L27.0 161.3L28.0 160.9L29.0 160.5L30.0 160.1L31.0 159.7L32.0 159.3L33.0 158.8L34.0 158.4L35.0 157.9L36.0 157.3L37.0 156.8L38.0 156.2L39.0 155.6L40.0 155.0L41.0 154.3L42.0 153.6L43.0 152.9L44.0 152.2L45.0 151.4L46.0 150.6L47.0 149.8L48.0 149.0L49.0 148.1L50.0 147.2L51.0 146.2L52.0 145.2L53.0 144.2L54.0 143.2L55.0 142.1L56.0 141.0L57.0 139.9L58.0 138.7L59.0 137.5L60.0 136.3L61.0 135.0L62.0 133.7L63.0 132.4L64.0 131.1L65.0 129.7L66.0 128.3L67.0 126.8L68.0 125.3L69.0 123.8L70.0 122.3L71.0 120.8L72.0 119.2L73.0 117.6L74.0 116.0L75.0 114.3L76.0 112.7L77.0 111.0L78.0 109.3L79.0 107.6L80.0 105.9L81.0 104.2L82.0 102.5L83.0 100.7L84.0 99.0L85.0 97.2L86.0 95.5L87.0 93.8L88.0 92.0L89.0 90.3L90.0 88.6L91.0 86.9L92.0 85.2L93.0 83.5L94.0 81.8L95.0 80.2L96.0 78.6L97.0 77.0L98.0 75.4L99.0 73.9L100.0 72.4L101.0 70.9L102.0 69.5L103.0 68.1L104.0 66.8L105.0 65.5L106.0 64.3L107.0 63.1L108.0 61.9L109.0 60.8L110.0 59.8L111.0 58.8L112.0 57.9L113.0 57.1L114.0 56.3L115.0 55.5L116.0 54.9L117.0 54.3L118.0 53.7L119.0 53.3L120.0 52.9L121.0 52.6L122.0 52.3L123.0 52.1L124.0 52.0L125.0 52.0L126.0 52.0L127.0 52.1L128.0 52.3L129.0 52.6L130.0 52.9L131.0 53.3L132.0 53.7L133.0 54.3L134.0 54.9L135.0 55.5L136.0 56.3L137.0 57.1L138.0 57.9L139.0 58.8L140.0 59.8L141.0 60.8L142.0 61.9L143.0 63.1L144.0 64.3L145.0 65.5L146.0 66.8L147.0 68.1L148.0 69.5L149.0 70.9L150.0 72.4L151.0 73.9L152.0 75.4L153.0 77.0L154.0 78.6L155.0 80.2L156.0 81.8L157.0 83.5L158.0 85.2L159.0 86.9L160.0 88.6L161.0 90.3L162.0 92.0L163.0 93.8L164.0 95.5L165.0 97.2L166.0 99.0L167.0 100.7L168.0 102.5L169.0 104.2L170.0 105.9L171.0 107.6L172.0 109.3L173.0 111.0L174.0 112.7L175.0 114.3L176.0 116.0L177.0 117.6L178.0 119.2L179.0 120.8L180.0 122.3L181.0 123.8L182.0 125.3L183.0 126.8L184.0 128.3L185.0 129.7L186.0 131.1L187.0 132.4L188.0 133.7L189.0 135.0L190.0 136.3L191.0 137.5L192.0 138.7L193.0 139.9L194.0 141.0L195.0 142.1L196.0 143.2L197.0 144.2L198.0 145.2L199.0 146.2L200.0 147.2L201.0 148.1L202.0 149.0L203.0 149.8L204.0 150.6L205.0 151.4L206.0 152.2L207.0 152.9L208.0 153.6L209.0 154.3L210.0 155.0L211.0 155.6L212.0 156.2L213.0 156.8L214.0 157.3L215.0 157.9L216.0 158.4L217.0 158.8L218.0 159.3L219.0 159.7L220.0 160.1L221.0 160.5L222.0 160.9L223.0 161.3L224.0 161.6L225.0 161.9L226.0 162.3L227.0 162.5L228.0 162.8L229.0 163.1L230.0 163.3L231.0 163.6L232.0 163.8L233.0 164.0L234.0 164.2L235.0 164.4L236.0 164.6"/>
<path class="dash" d="M61 170V135.0"/>
<path class="dash" d="M93 170V83.5"/>
<path class="dash" d="M157 170V83.5"/>
<path class="dash" d="M189 170V135.0"/>
<path class="axis" d="M125 174V44M10 170H240"/>
<text x="125" y="194" text-anchor="middle" fill="currentColor" stroke="none">Aptitude</text>
<path class="area" d="M264.0 164.6L265.0 164.4L266.0 164.2L267.0 164.0L268.0 163.8L269.0 163.6L270.0 163.3L271.0 163.1L272.0 162.8L273.0 162.5L274.0 162.3L275.0 161.9L276.0 161.6L277.0 161.3L278.0 160.9L279.0 160.5L280.0 160.1L281.0 159.7L282.0 159.3L283.0 158.8L284.0 158.4L285.0 157.9L286.0 157.3L287.0 156.8L288.0 156.2L289.0 155.6L290.0 155.0L291.0 154.3L292.0 153.6L293.0 152.9L294.0 152.2L295.0 151.4L296.0 150.6L297.0 149.8L298.0 149.0L299.0 148.1L300.0 147.2L301.0 146.2L302.0 145.2L303.0 144.2L304.0 143.2L305.0 142.1L306.0 141.0L307.0 139.9L308.0 138.7L309.0 137.5L310.0 136.3L311.0 135.0L312.0 133.7L313.0 132.4L314.0 131.1L315.0 129.7L316.0 128.3L317.0 126.8L318.0 125.3L319.0 123.8L320.0 122.3L321.0 120.8L322.0 119.2L323.0 117.6L324.0 116.0L325.0 114.3L326.0 112.7L327.0 111.0L328.0 109.3L329.0 107.6L330.0 105.9L331.0 104.2L332.0 102.5L333.0 100.7L334.0 99.0L335.0 97.2L336.0 95.5L337.0 93.8L338.0 92.0L339.0 90.3L340.0 88.6L341.0 86.9L342.0 85.2L343.0 83.5L344.0 81.8L345.0 80.2L346.0 78.6L347.0 77.0L348.0 75.4L349.0 73.9L350.0 72.4L351.0 70.9L352.0 69.5L353.0 68.1L354.0 66.8L355.0 65.5L356.0 64.3L357.0 63.1L358.0 61.9L359.0 60.8L360.0 59.8L361.0 58.8L362.0 57.9L363.0 57.1L364.0 56.3L365.0 55.5L366.0 54.9L367.0 54.3L368.0 53.7L369.0 53.3L370.0 52.9L371.0 52.6L372.0 52.3L373.0 52.1L374.0 52.0L375.0 52.0L376.0 52.0L377.0 52.1L378.0 52.3L379.0 52.6L380.0 52.9L381.0 53.3L382.0 53.7L383.0 54.3L384.0 54.9L385.0 55.5L386.0 56.3L387.0 57.1L388.0 57.9L389.0 58.8L390.0 59.8L391.0 60.8L392.0 61.9L393.0 63.1L394.0 64.3L395.0 65.5L396.0 66.8L397.0 68.1L398.0 69.5L399.0 70.9L400.0 72.4L401.0 73.9L402.0 75.4L403.0 77.0L404.0 78.6L405.0 80.2L406.0 81.8L407.0 83.5L408.0 85.2L409.0 86.9L410.0 88.6L411.0 90.3L412.0 92.0L413.0 93.8L414.0 95.5L415.0 97.2L416.0 99.0L417.0 100.7L418.0 102.5L419.0 104.2L420.0 105.9L421.0 107.6L422.0 109.3L423.0 111.0L424.0 112.7L425.0 114.3L426.0 116.0L427.0 117.6L428.0 119.2L429.0 120.8L430.0 122.3L431.0 123.8L432.0 125.3L433.0 126.8L434.0 128.3L435.0 129.7L436.0 131.1L437.0 132.4L438.0 133.7L439.0 135.0L440.0 136.3L441.0 137.5L442.0 138.7L443.0 139.9L444.0 141.0L445.0 142.1L446.0 143.2L447.0 144.2L448.0 145.2L449.0 146.2L450.0 147.2L451.0 148.1L452.0 149.0L453.0 149.8L454.0 150.6L455.0 151.4L456.0 152.2L457.0 152.9L458.0 153.6L459.0 154.3L460.0 155.0L461.0 155.6L462.0 156.2L463.0 156.8L464.0 157.3L465.0 157.9L466.0 158.4L467.0 158.8L468.0 159.3L469.0 159.7L470.0 160.1L471.0 160.5L472.0 160.9L473.0 161.3L474.0 161.6L475.0 161.9L476.0 162.3L477.0 162.5L478.0 162.8L479.0 163.1L480.0 163.3L481.0 163.6L482.0 163.8L483.0 164.0L484.0 164.2L485.0 164.4L486.0 164.6V170H264.0Z"/>
<path class="curve" d="M264.0 164.6L265.0 164.4L266.0 164.2L267.0 164.0L268.0 163.8L269.0 163.6L270.0 163.3L271.0 163.1L272.0 162.8L273.0 162.5L274.0 162.3L275.0 161.9L276.0 161.6L277.0 161.3L278.0 160.9L279.0 160.5L280.0 160.1L281.0 159.7L282.0 159.3L283.0 158.8L284.0 158.4L285.0 157.9L286.0 157.3L287.0 156.8L288.0 156.2L289.0 155.6L290.0 155.0L291.0 154.3L292.0 153.6L293.0 152.9L294.0 152.2L295.0 151.4L296.0 150.6L297.0 149.8L298.0 149.0L299.0 148.1L300.0 147.2L301.0 146.2L302.0 145.2L303.0 144.2L304.0 143.2L305.0 142.1L306.0 141.0L307.0 139.9L308.0 138.7L309.0 137.5L310.0 136.3L311.0 135.0L312.0 133.7L313.0 132.4L314.0 131.1L315.0 129.7L316.0 128.3L317.0 126.8L318.0 125.3L319.0 123.8L320.0 122.3L321.0 120.8L322.0 119.2L323.0 117.6L324.0 116.0L325.0 114.3L326.0 112.7L327.0 111.0L328.0 109.3L329.0 107.6L330.0 105.9L331.0 104.2L332.0 102.5L333.0 100.7L334.0 99.0L335.0 97.2L336.0 95.5L337.0 93.8L338.0 92.0L339.0 90.3L340.0 88.6L341.0 86.9L342.0 85.2L343.0 83.5L344.0 81.8L345.0 80.2L346.0 78.6L347.0 77.0L348.0 75.4L349.0 73.9L350.0 72.4L351.0 70.9L352.0 69.5L353.0 68.1L354.0 66.8L355.0 65.5L356.0 64.3L357.0 63.1L358.0 61.9L359.0 60.8L360.0 59.8L361.0 58.8L362.0 57.9L363.0 57.1L364.0 56.3L365.0 55.5L366.0 54.9L367.0 54.3L368.0 53.7L369.0 53.3L370.0 52.9L371.0 52.6L372.0 52.3L373.0 52.1L374.0 52.0L375.0 52.0L376.0 52.0L377.0 52.1L378.0 52.3L379.0 52.6L380.0 52.9L381.0 53.3L382.0 53.7L383.0 54.3L384.0 54.9L385.0 55.5L386.0 56.3L387.0 57.1L388.0 57.9L389.0 58.8L390.0 59.8L391.0 60.8L392.0 61.9L393.0 63.1L394.0 64.3L395.0 65.5L396.0 66.8L397.0 68.1L398.0 69.5L399.0 70.9L400.0 72.4L401.0 73.9L402.0 75.4L403.0 77.0L404.0 78.6L405.0 80.2L406.0 81.8L407.0 83.5L408.0 85.2L409.0 86.9L410.0 88.6L411.0 90.3L412.0 92.0L413.0 93.8L414.0 95.5L415.0 97.2L416.0 99.0L417.0 100.7L418.0 102.5L419.0 104.2L420.0 105.9L421.0 107.6L422.0 109.3L423.0 111.0L424.0 112.7L425.0 114.3L426.0 116.0L427.0 117.6L428.0 119.2L429.0 120.8L430.0 122.3L431.0 123.8L432.0 125.3L433.0 126.8L434.0 128.3L435.0 129.7L436.0 131.1L437.0 132.4L438.0 133.7L439.0 135.0L440.0 136.3L441.0 137.5L442.0 138.7L443.0 139.9L444.0 141.0L445.0 142.1L446.0 143.2L447.0 144.2L448.0 145.2L449.0 146.2L450.0 147.2L451.0 148.1L452.0 149.0L453.0 149.8L454.0 150.6L455.0 151.4L456.0 152.2L457.0 152.9L458.0 153.6L459.0 154.3L460.0 155.0L461.0 155.6L462.0 156.2L463.0 156.8L464.0 157.3L465.0 157.9L466.0 158.4L467.0 158.8L468.0 159.3L469.0 159.7L470.0 160.1L471.0 160.5L472.0 160.9L473.0 161.3L474.0 161.6L475.0 161.9L476.0 162.3L477.0 162.5L478.0 162.8L479.0 163.1L480.0 163.3L481.0 163.6L482.0 163.8L483.0 164.0L484.0 164.2L485.0 164.4L486.0 164.6"/>
<path class="dash" d="M311 170V135.0"/>
<path class="dash" d="M343 170V83.5"/>
<path class="dash" d="M407 170V83.5"/>
<path class="dash" d="M439 170V135.0"/>
<path class="axis" d="M375 174V44M260 170H490"/>
<text x="375" y="194" text-anchor="middle" fill="currentColor" stroke="none">Achievement</text>
</svg>
</figure>

And this is what happens if you get each learner to move at their optimal pace:

<figure class="drawing" style="max-width: 600px">
<svg viewBox="0 0 500 204" role="img" aria-label="Optimal Instruction. Aptitude follows a bell curve, but achievement bunches up at the high end" fill="none" stroke="currentColor">
<text x="250" y="24" text-anchor="middle" fill="currentColor" stroke="none" class="strong">Optimal Instruction</text>
<path class="area" d="M14.0 164.6L15.0 164.4L16.0 164.2L17.0 164.0L18.0 163.8L19.0 163.6L20.0 163.3L21.0 163.1L22.0 162.8L23.0 162.5L24.0 162.3L25.0 161.9L26.0 161.6L27.0 161.3L28.0 160.9L29.0 160.5L30.0 160.1L31.0 159.7L32.0 159.3L33.0 158.8L34.0 158.4L35.0 157.9L36.0 157.3L37.0 156.8L38.0 156.2L39.0 155.6L40.0 155.0L41.0 154.3L42.0 153.6L43.0 152.9L44.0 152.2L45.0 151.4L46.0 150.6L47.0 149.8L48.0 149.0L49.0 148.1L50.0 147.2L51.0 146.2L52.0 145.2L53.0 144.2L54.0 143.2L55.0 142.1L56.0 141.0L57.0 139.9L58.0 138.7L59.0 137.5L60.0 136.3L61.0 135.0L62.0 133.7L63.0 132.4L64.0 131.1L65.0 129.7L66.0 128.3L67.0 126.8L68.0 125.3L69.0 123.8L70.0 122.3L71.0 120.8L72.0 119.2L73.0 117.6L74.0 116.0L75.0 114.3L76.0 112.7L77.0 111.0L78.0 109.3L79.0 107.6L80.0 105.9L81.0 104.2L82.0 102.5L83.0 100.7L84.0 99.0L85.0 97.2L86.0 95.5L87.0 93.8L88.0 92.0L89.0 90.3L90.0 88.6L91.0 86.9L92.0 85.2L93.0 83.5L94.0 81.8L95.0 80.2L96.0 78.6L97.0 77.0L98.0 75.4L99.0 73.9L100.0 72.4L101.0 70.9L102.0 69.5L103.0 68.1L104.0 66.8L105.0 65.5L106.0 64.3L107.0 63.1L108.0 61.9L109.0 60.8L110.0 59.8L111.0 58.8L112.0 57.9L113.0 57.1L114.0 56.3L115.0 55.5L116.0 54.9L117.0 54.3L118.0 53.7L119.0 53.3L120.0 52.9L121.0 52.6L122.0 52.3L123.0 52.1L124.0 52.0L125.0 52.0L126.0 52.0L127.0 52.1L128.0 52.3L129.0 52.6L130.0 52.9L131.0 53.3L132.0 53.7L133.0 54.3L134.0 54.9L135.0 55.5L136.0 56.3L137.0 57.1L138.0 57.9L139.0 58.8L140.0 59.8L141.0 60.8L142.0 61.9L143.0 63.1L144.0 64.3L145.0 65.5L146.0 66.8L147.0 68.1L148.0 69.5L149.0 70.9L150.0 72.4L151.0 73.9L152.0 75.4L153.0 77.0L154.0 78.6L155.0 80.2L156.0 81.8L157.0 83.5L158.0 85.2L159.0 86.9L160.0 88.6L161.0 90.3L162.0 92.0L163.0 93.8L164.0 95.5L165.0 97.2L166.0 99.0L167.0 100.7L168.0 102.5L169.0 104.2L170.0 105.9L171.0 107.6L172.0 109.3L173.0 111.0L174.0 112.7L175.0 114.3L176.0 116.0L177.0 117.6L178.0 119.2L179.0 120.8L180.0 122.3L181.0 123.8L182.0 125.3L183.0 126.8L184.0 128.3L185.0 129.7L186.0 131.1L187.0 132.4L188.0 133.7L189.0 135.0L190.0 136.3L191.0 137.5L192.0 138.7L193.0 139.9L194.0 141.0L195.0 142.1L196.0 143.2L197.0 144.2L198.0 145.2L199.0 146.2L200.0 147.2L201.0 148.1L202.0 149.0L203.0 149.8L204.0 150.6L205.0 151.4L206.0 152.2L207.0 152.9L208.0 153.6L209.0 154.3L210.0 155.0L211.0 155.6L212.0 156.2L213.0 156.8L214.0 157.3L215.0 157.9L216.0 158.4L217.0 158.8L218.0 159.3L219.0 159.7L220.0 160.1L221.0 160.5L222.0 160.9L223.0 161.3L224.0 161.6L225.0 161.9L226.0 162.3L227.0 162.5L228.0 162.8L229.0 163.1L230.0 163.3L231.0 163.6L232.0 163.8L233.0 164.0L234.0 164.2L235.0 164.4L236.0 164.6V170H14.0Z"/>
<path class="curve" d="M14.0 164.6L15.0 164.4L16.0 164.2L17.0 164.0L18.0 163.8L19.0 163.6L20.0 163.3L21.0 163.1L22.0 162.8L23.0 162.5L24.0 162.3L25.0 161.9L26.0 161.6L27.0 161.3L28.0 160.9L29.0 160.5L30.0 160.1L31.0 159.7L32.0 159.3L33.0 158.8L34.0 158.4L35.0 157.9L36.0 157.3L37.0 156.8L38.0 156.2L39.0 155.6L40.0 155.0L41.0 154.3L42.0 153.6L43.0 152.9L44.0 152.2L45.0 151.4L46.0 150.6L47.0 149.8L48.0 149.0L49.0 148.1L50.0 147.2L51.0 146.2L52.0 145.2L53.0 144.2L54.0 143.2L55.0 142.1L56.0 141.0L57.0 139.9L58.0 138.7L59.0 137.5L60.0 136.3L61.0 135.0L62.0 133.7L63.0 132.4L64.0 131.1L65.0 129.7L66.0 128.3L67.0 126.8L68.0 125.3L69.0 123.8L70.0 122.3L71.0 120.8L72.0 119.2L73.0 117.6L74.0 116.0L75.0 114.3L76.0 112.7L77.0 111.0L78.0 109.3L79.0 107.6L80.0 105.9L81.0 104.2L82.0 102.5L83.0 100.7L84.0 99.0L85.0 97.2L86.0 95.5L87.0 93.8L88.0 92.0L89.0 90.3L90.0 88.6L91.0 86.9L92.0 85.2L93.0 83.5L94.0 81.8L95.0 80.2L96.0 78.6L97.0 77.0L98.0 75.4L99.0 73.9L100.0 72.4L101.0 70.9L102.0 69.5L103.0 68.1L104.0 66.8L105.0 65.5L106.0 64.3L107.0 63.1L108.0 61.9L109.0 60.8L110.0 59.8L111.0 58.8L112.0 57.9L113.0 57.1L114.0 56.3L115.0 55.5L116.0 54.9L117.0 54.3L118.0 53.7L119.0 53.3L120.0 52.9L121.0 52.6L122.0 52.3L123.0 52.1L124.0 52.0L125.0 52.0L126.0 52.0L127.0 52.1L128.0 52.3L129.0 52.6L130.0 52.9L131.0 53.3L132.0 53.7L133.0 54.3L134.0 54.9L135.0 55.5L136.0 56.3L137.0 57.1L138.0 57.9L139.0 58.8L140.0 59.8L141.0 60.8L142.0 61.9L143.0 63.1L144.0 64.3L145.0 65.5L146.0 66.8L147.0 68.1L148.0 69.5L149.0 70.9L150.0 72.4L151.0 73.9L152.0 75.4L153.0 77.0L154.0 78.6L155.0 80.2L156.0 81.8L157.0 83.5L158.0 85.2L159.0 86.9L160.0 88.6L161.0 90.3L162.0 92.0L163.0 93.8L164.0 95.5L165.0 97.2L166.0 99.0L167.0 100.7L168.0 102.5L169.0 104.2L170.0 105.9L171.0 107.6L172.0 109.3L173.0 111.0L174.0 112.7L175.0 114.3L176.0 116.0L177.0 117.6L178.0 119.2L179.0 120.8L180.0 122.3L181.0 123.8L182.0 125.3L183.0 126.8L184.0 128.3L185.0 129.7L186.0 131.1L187.0 132.4L188.0 133.7L189.0 135.0L190.0 136.3L191.0 137.5L192.0 138.7L193.0 139.9L194.0 141.0L195.0 142.1L196.0 143.2L197.0 144.2L198.0 145.2L199.0 146.2L200.0 147.2L201.0 148.1L202.0 149.0L203.0 149.8L204.0 150.6L205.0 151.4L206.0 152.2L207.0 152.9L208.0 153.6L209.0 154.3L210.0 155.0L211.0 155.6L212.0 156.2L213.0 156.8L214.0 157.3L215.0 157.9L216.0 158.4L217.0 158.8L218.0 159.3L219.0 159.7L220.0 160.1L221.0 160.5L222.0 160.9L223.0 161.3L224.0 161.6L225.0 161.9L226.0 162.3L227.0 162.5L228.0 162.8L229.0 163.1L230.0 163.3L231.0 163.6L232.0 163.8L233.0 164.0L234.0 164.2L235.0 164.4L236.0 164.6"/>
<path class="dash" d="M61 170V135.0"/>
<path class="dash" d="M93 170V83.5"/>
<path class="dash" d="M157 170V83.5"/>
<path class="dash" d="M189 170V135.0"/>
<path class="axis" d="M125 174V44M10 170H240"/>
<text x="125" y="194" text-anchor="middle" fill="currentColor" stroke="none">Aptitude</text>
<path class="area" d="M264.0 167.0L265.0 167.0L266.0 167.0L267.0 167.0L268.0 167.0L269.0 167.0L270.0 167.0L271.0 167.0L272.0 167.0L273.0 167.0L274.0 167.0L275.0 167.0L276.0 167.0L277.0 167.0L278.0 167.0L279.0 167.0L280.0 167.0L281.0 167.0L282.0 167.0L283.0 167.0L284.0 167.0L285.0 166.9L286.0 166.9L287.0 166.9L288.0 166.9L289.0 166.9L290.0 166.9L291.0 166.9L292.0 166.9L293.0 166.9L294.0 166.9L295.0 166.9L296.0 166.9L297.0 166.8L298.0 166.8L299.0 166.8L300.0 166.8L301.0 166.8L302.0 166.8L303.0 166.7L304.0 166.7L305.0 166.7L306.0 166.7L307.0 166.7L308.0 166.6L309.0 166.6L310.0 166.6L311.0 166.5L312.0 166.5L313.0 166.4L314.0 166.4L315.0 166.3L316.0 166.3L317.0 166.2L318.0 166.2L319.0 166.1L320.0 166.0L321.0 166.0L322.0 165.9L323.0 165.8L324.0 165.7L325.0 165.6L326.0 165.5L327.0 165.4L328.0 165.3L329.0 165.2L330.0 165.1L331.0 164.9L332.0 164.8L333.0 164.6L334.0 164.5L335.0 164.3L336.0 164.1L337.0 163.9L338.0 163.7L339.0 163.5L340.0 163.3L341.0 163.0L342.0 162.8L343.0 162.5L344.0 162.2L345.0 161.9L346.0 161.6L347.0 161.3L348.0 161.0L349.0 160.6L350.0 160.2L351.0 159.9L352.0 159.4L353.0 159.0L354.0 158.6L355.0 158.1L356.0 157.6L357.0 157.1L358.0 156.6L359.0 156.0L360.0 155.4L361.0 154.8L362.0 154.2L363.0 153.5L364.0 152.9L365.0 152.2L366.0 151.4L367.0 150.7L368.0 149.9L369.0 149.1L370.0 148.3L371.0 147.4L372.0 146.5L373.0 145.6L374.0 144.6L375.0 143.7L376.0 142.6L377.0 141.6L378.0 140.5L379.0 139.4L380.0 138.3L381.0 137.2L382.0 136.0L383.0 134.8L384.0 133.5L385.0 132.3L386.0 131.0L387.0 129.7L388.0 128.3L389.0 126.9L390.0 125.5L391.0 124.1L392.0 122.7L393.0 121.2L394.0 119.7L395.0 118.2L396.0 116.7L397.0 115.1L398.0 113.6L399.0 112.0L400.0 110.4L401.0 108.8L402.0 107.1L403.0 105.5L404.0 103.9L405.0 102.2L406.0 100.6L407.0 98.9L408.0 97.2L409.0 95.6L410.0 93.9L411.0 92.3L412.0 90.6L413.0 89.0L414.0 87.4L415.0 85.7L416.0 84.1L417.0 82.5L418.0 81.0L419.0 79.4L420.0 77.9L421.0 76.4L422.0 74.9L423.0 73.5L424.0 72.1L425.0 70.7L426.0 69.3L427.0 68.0L428.0 66.7L429.0 65.5L430.0 64.3L431.0 63.2L432.0 62.1L433.0 61.0L434.0 60.0L435.0 59.1L436.0 58.2L437.0 57.4L438.0 56.6L439.0 55.9L440.0 55.2L441.0 54.6L442.0 54.1L443.0 53.6L444.0 53.2L445.0 52.8L446.0 52.5L447.0 52.3L448.0 52.1L449.0 52.0L450.0 52.0L451.0 52.3L452.0 53.4L453.0 55.0L454.0 57.3L455.0 60.2L456.0 63.6L457.0 67.5L458.0 71.8L459.0 76.5L460.0 81.5L461.0 86.6L462.0 91.9L463.0 97.2L464.0 102.6L465.0 107.9L466.0 113.1L467.0 118.1L468.0 122.9L469.0 127.5L470.0 131.8L471.0 135.8L472.0 139.5L473.0 143.0L474.0 146.1L475.0 148.9L476.0 151.4L477.0 153.7L478.0 155.7L479.0 157.4L480.0 159.0L481.0 160.3L482.0 161.4L483.0 162.4L484.0 163.2L485.0 163.9L486.0 164.5V170H264.0Z"/>
<path class="curve" d="M264.0 167.0L265.0 167.0L266.0 167.0L267.0 167.0L268.0 167.0L269.0 167.0L270.0 167.0L271.0 167.0L272.0 167.0L273.0 167.0L274.0 167.0L275.0 167.0L276.0 167.0L277.0 167.0L278.0 167.0L279.0 167.0L280.0 167.0L281.0 167.0L282.0 167.0L283.0 167.0L284.0 167.0L285.0 166.9L286.0 166.9L287.0 166.9L288.0 166.9L289.0 166.9L290.0 166.9L291.0 166.9L292.0 166.9L293.0 166.9L294.0 166.9L295.0 166.9L296.0 166.9L297.0 166.8L298.0 166.8L299.0 166.8L300.0 166.8L301.0 166.8L302.0 166.8L303.0 166.7L304.0 166.7L305.0 166.7L306.0 166.7L307.0 166.7L308.0 166.6L309.0 166.6L310.0 166.6L311.0 166.5L312.0 166.5L313.0 166.4L314.0 166.4L315.0 166.3L316.0 166.3L317.0 166.2L318.0 166.2L319.0 166.1L320.0 166.0L321.0 166.0L322.0 165.9L323.0 165.8L324.0 165.7L325.0 165.6L326.0 165.5L327.0 165.4L328.0 165.3L329.0 165.2L330.0 165.1L331.0 164.9L332.0 164.8L333.0 164.6L334.0 164.5L335.0 164.3L336.0 164.1L337.0 163.9L338.0 163.7L339.0 163.5L340.0 163.3L341.0 163.0L342.0 162.8L343.0 162.5L344.0 162.2L345.0 161.9L346.0 161.6L347.0 161.3L348.0 161.0L349.0 160.6L350.0 160.2L351.0 159.9L352.0 159.4L353.0 159.0L354.0 158.6L355.0 158.1L356.0 157.6L357.0 157.1L358.0 156.6L359.0 156.0L360.0 155.4L361.0 154.8L362.0 154.2L363.0 153.5L364.0 152.9L365.0 152.2L366.0 151.4L367.0 150.7L368.0 149.9L369.0 149.1L370.0 148.3L371.0 147.4L372.0 146.5L373.0 145.6L374.0 144.6L375.0 143.7L376.0 142.6L377.0 141.6L378.0 140.5L379.0 139.4L380.0 138.3L381.0 137.2L382.0 136.0L383.0 134.8L384.0 133.5L385.0 132.3L386.0 131.0L387.0 129.7L388.0 128.3L389.0 126.9L390.0 125.5L391.0 124.1L392.0 122.7L393.0 121.2L394.0 119.7L395.0 118.2L396.0 116.7L397.0 115.1L398.0 113.6L399.0 112.0L400.0 110.4L401.0 108.8L402.0 107.1L403.0 105.5L404.0 103.9L405.0 102.2L406.0 100.6L407.0 98.9L408.0 97.2L409.0 95.6L410.0 93.9L411.0 92.3L412.0 90.6L413.0 89.0L414.0 87.4L415.0 85.7L416.0 84.1L417.0 82.5L418.0 81.0L419.0 79.4L420.0 77.9L421.0 76.4L422.0 74.9L423.0 73.5L424.0 72.1L425.0 70.7L426.0 69.3L427.0 68.0L428.0 66.7L429.0 65.5L430.0 64.3L431.0 63.2L432.0 62.1L433.0 61.0L434.0 60.0L435.0 59.1L436.0 58.2L437.0 57.4L438.0 56.6L439.0 55.9L440.0 55.2L441.0 54.6L442.0 54.1L443.0 53.6L444.0 53.2L445.0 52.8L446.0 52.5L447.0 52.3L448.0 52.1L449.0 52.0L450.0 52.0L451.0 52.3L452.0 53.4L453.0 55.0L454.0 57.3L455.0 60.2L456.0 63.6L457.0 67.5L458.0 71.8L459.0 76.5L460.0 81.5L461.0 86.6L462.0 91.9L463.0 97.2L464.0 102.6L465.0 107.9L466.0 113.1L467.0 118.1L468.0 122.9L469.0 127.5L470.0 131.8L471.0 135.8L472.0 139.5L473.0 143.0L474.0 146.1L475.0 148.9L476.0 151.4L477.0 153.7L478.0 155.7L479.0 157.4L480.0 159.0L481.0 160.3L482.0 161.4L483.0 162.4L484.0 163.2L485.0 163.9L486.0 164.5"/>
<path class="dash" d="M394 170V119.7"/>
<path class="dash" d="M422 170V74.9"/>
<path class="dash" d="M461 170V86.6"/>
<path class="dash" d="M472 170V139.5"/>
<path class="axis" d="M375 174V44M260 170H490"/>
<text x="375" y="194" text-anchor="middle" fill="currentColor" stroke="none">Achievement</text>
</svg>
</figure>

Graphs redrawn from: [Mastery learning. (2024, January 20). In Wikipedia. https://en.wikipedia.org/wiki/Mastery_learning
](https://en.wikipedia.org/wiki/Mastery_learning).

## Implementation in a code school

If you are teaching a single person to code, or do anything really, it is operationally straight-forward to implement MBL. But things get challenging if there is a group of learners.

Firstly you need a syllabus that lends itself to being consumed in a self-paced way. This means that the syllabus needs to be in a useful format so that learners can go through things as they need to.

The next thing you need are assessments. Lots and lots of assessments. One of the big challenges with MBR is the fact that it relies so heavily on people proving their skill at different points.

After that you need some learners who are motivated to move at a reasonable pace, mechanisms for seeing who needs help, mechanisms for tracking competence of a number of different skills over time...

The rabbit hole goes pretty deep.

Below is a description of some of the challenges of implementing MBR and some solutions to those problems.

### Learners can feel lost and disconnected

Learners are often used to classroom, group-paced courses where someone tells them what they will do and what is expected daily. MBL puts more control in the hands of the learner. This can make some people uncomfortable at first. Learners can feel alone in their work if peers are not working on the same thing.

Certain aspects of this can be addressed in different ways:

1. Setting expectations about how hard a person should be working. Eg: you should be working on this course for x hours per day without distraction
2. Having scrum-like daily standups where learners can share their plans and connect with a larger group
3. Getting more advanced learners to act as tutors and help with giving other learners feedback on tasks. Peer to peer teaching actually solves a lot of problems when done right, but it also has it's challenges
4. Learners should see how different tasks are related. Having some kind of learning roadmap helps learners feel less lost

A lot can be solved if you borrow from scrum practices.

### Learners might move too slowly

If there is a limited amount of time to finish a course, say 9 months, then learners will still have a minimum pace at which they would need to work.

If you know what tasks make up a course and how long those tasks take the average learner, then you can predict how long any learner will take to finish the whole course. Something like a [burndown chart](https://en.wikipedia.org/wiki/Burndown_chart) can be useful here.

Again, mechanisms associated with Agile are useful.

### How to choose and tune the "enrichment" activities

In traditional MBL, learners are made to sync up at regular intervals: The slower learners are given time to catch up, and the more advanced learners are given new material and tasks to stretch themselves.

Having regular syncs does simplify some of the operational aspects of the teaching process, but it does mean that the group needs to wait for the slower learners and it is still possible that the group would need to move forward before the slowest learners are able to. Imagine if an already slow learner takes sick leave, suddenly they would be suffering from catch-up-itis.

One thing that can be done to solve this is to give the faster learners very well-chosen enrichment activities so that the slower learners can take all the time they need. But if these enrichment activities take the faster learners away from the next critical tasks in the syllabus then that is also not great.

The ideal solution is to not require learners to sync up at all - let the faster learners move forward with their syllabus, and possibly stack a whole lot of non-critical enrichment tasks at the end of the syllabus. If those enrichment activities touch on and expand concepts covered earlier in the course all the better - this would get learners to recall and apply skills they learned before and solidify earlier knowledge.

Faster learners can also be enriched by taking on roles in peer-to-peer learning mechanisms such as reviewing projects and tutoring others. In this way the faster learners get to revise work they have done before and harden their knowledge. They also get to practice different "soft" skills critical for teamwork.

### Accountability

Online, self-paced courses typically have very low completion rates. There are many reasons for this. One reason is that there is no accountability and little support.

It is still necessary to have some kind of accountability mechanism built into the system. But, accountability doesn't need to be based on group timelines. Again, scrum-like standups work quite well - if learners talk about their plans, progress and problems in a group with a trained facilitator, then that has the effect of:

- surfacing issues
- accountability
- connection between learners

And if an issue surfaces, an advanced learner can take part in helping to solve the problem.

### Repeated interventions

If the pace of the different learners in a group is very different, then they will be in different places in their course. That means if multiple learners struggle with a specific piece of coursework, they will struggle at different times. This would mean they would need to be helped with the same thing at different times.

Instead of doing one lecture covering a topic in bulk for a bunch of learners, it might be necessary to do multiple individual interventions on that one topic over the course of weeks or months. This is expensive.

This is a big problem, but it can also be an opportunity - if an educator's role is to help a learner master a concept, then that educator will need to pay very close attention to the learner and their struggles. The educator will get feedback if their teaching techniques aren't working.

This means that educators will develop a better mental model of how learners progress to mastery. In the short term, this would mean that the educators level up their teaching game. It also means that repeated patterns of misunderstandings can be noted - syllabus content and teacher training can be upgraded.

### Teaching to the test

MBR is very assessment-heavy. A potential pitfall of this is that some teachers might "Teach to the test" to get learners to move forward. If a learner is consistently failing to move forward under the tutelage of a specific educator, then that educator might start to optimize for the wrong thing.

And if a learner is struggling to master a concept and doesn't even know what mastery means, then they might also optimize for passing over mastery. For example, in tech, a learner might end up cargo-culting in their projects and just writing code that they have been told to write because someone told them to (more on this later).

Here are a few things that can be done to alleviate this problem:

- train the teachers well
- monitor the teachers - if you can build up a peer review system among teachers, then problems can be noticed and addressed. Of course this requires having a few teachers floating around, so you need a certain minimum scale to get it right
- monitor project and assessment submissions from learners - if they are starting to look eerily similar in weird ways, for example, if all the learners are applying an unusual algorithm in the same place or organizing their code in a specific non-obvious way, then something has gone wrong with the peer to peer learning mechanism and needs to be addressed. This is critical. Cargo-culting kills mastery.
- design projects and assessments well - inject nuance and problem-solving into assessments so that there is not just one right answer
- have multiple mechanisms to assess the same thing. If there is a library of assessments that assess the same skill in different ways, and the learners are given assessments at random, it makes teaching to the test much more challenging.
- spaced-repitition: Trying to build the perfect assessment mechanism is quite hard - there are diminishing returns. At some point you need to say the assessment is good enough. By revisiting concepts in different ways during a course, learners get multiple chances to prove their mastery while not being held back. This does take a bit of craftsmanship.

### Detecting struggle

If a learner is falling behind their peers, then there can be many different causes:

- maybe they had some sick leave
- maybe they struggled with understanding some earlier concepts and they are now happily speeding up
- maybe they are struggling with the work at hand
- maybe they are taking part in a high-stakes tango competition

In MBL courses, learners who are genuinely struggling can get stuck - their progress can get blocked. It, therefore, becomes necessary to find ways to detect who is struggling so that they can get the help they need when they need it. Making a spreadsheet and tracking a bunch of percentage scores will no longer cut it.

It becomes helpful to track:

- task duration per learner: This can be compared to the average pace
- number of failed assessments per task per learner: For example, if a learner keeps trying to submit a project and is never quite over the line, that needs to be addressed. Maybe for certain tasks, it is normal to prove mastery on the first attempt, and others tend to take more attempts and need more support
- progress towards a goal. For example, in a coding course, you might want to track if learners are making commits on their code, if they are not then they might be stuck

With all this information, you would be able to see who is struggling, on what, and for how long. This makes it possible to give learners just-in-time help. It also makes it possible to triage that help.

It also becomes possible to get good metrics about the course material itself. This is very useful. For example, if you knew that people typically struggle on a specific learning task then the content for that task could be upgraded in many different ways.

### Teachers need more skill and focus

Mastery-based learning requires teachers who can impart mastery to struggling learners. This is a lot harder than running a classroom and accepting a minimum passing grade. It takes more domain expertise, interpersonal finesse, and teaching skills than standard cohort-paced teaching mechanisms.

On the other hand, MBL also helps to create more skilled teachers and better courses because:

- teachers become very aware of all the ways a learner can misunderstand a task; this comes from repeated bouts of focused, personalized teaching. The teachers get focused practice
- teachers are able to learn about how specific learning tasks cause struggle to learners and can tune and supplement those tasks so that learners are more able to learn what they need to without help. This can be a bit of a balancing act - you never want to spoonfeed a learner or set them up for pointless struggle. (not all struggle is pointless)

### Low aptitude resource sinks

If you accepted a literal brick into a mastery-based course, then all the interventions in the world would not help it to achieve mastery. Ag shame.

If you accept a particularly low aptitude learner, then, of course, they would end up needing more TLC than a high aptitude learner. This can lead to a lot of resources being poured into people who are unlikely to succeed.

There are two main mechanisms to address this:

1. be strict on who gets accepted to the course
2. put a cap on how much staff-time each learner can get in a given period. For example, a maximum of three staff-led tutoring sessions per week

Besides that, it is always worth working towards:

1. better teachers: teaching is a skill that can be learned. Investing in this skill makes teachers more able to efficiently help people who can't teach themselves
2. Better content: Sometimes learners get stuck because things were stated in a confusing way, or they were asked to do too much too soon. Content improvements can permanently squash certain problems

### Less attention is given to the high-aptitude learners

The struggling learners get all the time and attention of the educators. The learners who don't need help might get ignored for the most part - they are doing fine so they don't need anything.

On the one hand, this is good - faster learners don't get their time wasted by being forced to attend classes they don't need, and the people who need help get it. On the other hand, higher-aptitude learners can feel disconnected. They might feel like they are not getting the attention they signed up for.

This is a tricky problem to solve. Classic MBL says that the faster learners can be given "enrichment" activities to keep them feeling engaged and to reward their progress. I argued earlier that it often makes sense to let faster learners move forward with the course and then stack educational enrichment tasks at the end.

Here are a few things that work quite well. Faster learners can:

- assist with daily standups and get a bit more hands-on experience with agile practices
- act as a tutor to level up their communication skills while refreshing and hardening their knowledge
- assist with preliminary reviews of other learners' projects, this will expose them to different ways that people solve similar problems and, again, act as a refresher of earlier material
- simply finish the course quickly and move on to other opportunities, that's not exactly a bad thing

### Diminishing returns

MBL puts a lot of emphasis on assessment. If a learner does not prove "mastery" then they don't get to move forward. But "mastery" is not a fixed target.

If an educator tries to make the perfect assessment then that could have a lot of moving parts - tests, projects, interviews, group and individual work... Getting it perfect is expensive for the educators, and learners alike.

It is actually useful to be intentional about having a limit to the effectiveness of an assessment. You need to decide how good is "good enough".

That might not sound a look like mastery, but it is alright because:

- Knowledge builds on knowledge - concepts covered earlier in a course should show up later on in different ways because advanced concepts contain the basic ones. So many things would be assessed again by default. If it looks like a learner has probably mastered a skill and then they can't apply that skill later on, they get more support from teachers
- interleaving is known to improve retention, so it is useful to intentionally revisit earlier concepts in different ways regardless. Assessing a person's skill once some time has passed is good for them.

Even with this it is a challenge to decide on exactly how well a learner should score before moving forward. Setting the threshold too low would result in struggles later on in the course, problems would become visible and it would be possible to spend time with struggling learners and tune earlier assessments.

On the other hand, if the assessment is too strict, then it can lead to other problems. Inexpert teachers can end up "teaching to the test" instead of teaching for mastery, and learners can also become rigid in their ideas of what is good enough.

### Cargo-culting

[Cargo-culting](https://en.wikipedia.org/wiki/Cargo_cult_programming) is a common problem in software development. TLDR; it means that some people write code in a specific way because they are mimicking something they have seen before rather than because they thought through what should be written. It's almost ritualistic and is a symptom of a lack of understanding.

In an assessment-heavy and project-based software development course it is possible that many learners will misunderstand feedback on their work. They might get feedback on a project and come to the conclusion that "you should write your code like this because the teacher said so" instead of actually mastering the reasons behind the feedback.

This can become a hard problem because it can be difficult to detect in an individual. And it is made worse if learners take part in any peer-to-peer project reviews and training. A learner might tell another learner to do their project in a specific way so that they can pass instead of conveying why something is considered good or bad practice.

There are a few ways to address this:

Don't expect perfection from learners when they hand in projects. Have a certain "good enough" measure that doesn't leave the learners feeling helpless. If a learner hands in less-than-perfect code, gets push-back, and is told to fix five different things, and the reasons behind those things are not explained well, then the learner might slip into a mode of just doing what they are told to do.

A tactic that works for software courses is to build learner projects in multiple parts. In the first part of a project the learner can write code that "just works". And then, in the next iteration, the learner can be asked to make the code "professional." Early in a course, separating the assessment of "functionality" and "style" helps the learner categorize and apply any feedback given.

Of course in advanced projects the "style" of the code matters more and more - if a learner writes code that is tightly coupled and uncohesive then they will struggle.

Another thing that can be done is: Teachers can be coached not to say things like "do it like this" but rather "read this article" or "spend some time finding out about best practice for ...". This can take a bit more time and care.

Lastly, it's possible to detect cargo-culting in a large enough group. If you review a few learner projects and those projects all do something weird and weirdly similar then it could mean that some "do it this way" lesson has been learned and shared among a group.

### Marking bottlenecks

If a learner needs to demonstrate mastery by doing a project, then that project needs to be marked before the learner can move forward. This puts a lot of time pressure on educators. Learners get frustrated if they are made to wait for feedback.

There are a few solutions to this as well:

- courses need not be strictly linear. Learning tasks can be more like a directed graph than a straight line. This means that if a learner is blocked on one task, there should be other tasks that they are not blocked on. For example, suppose a learner just submitted a project demonstrating mastery of fundamental express.js usage and is waiting for feedback. In that case, they can start working on something from another branch of the skill tree, such as SQL. Interleaving different areas of knowledge is useful for the learner
- automate marking as much as possible: In software development courses, it is often possible to speed up markers by running automated tests and static code analysis. It is still often useful to have a human in the loop, especially for more advanced projects

## Dear educators

When first hearing about MBR it's easy to jump to the conclusion that everyone should be doing it. It's so very good for the learners. But it is quite tricky to pull off, especially at scale.

A lot of MBR's early successes came from situations where it was applied in a blended way, for example by allowing learners to be reassessed on skills only a certain limited number of times and by getting a larger cohort to sync up periodically by adding extra optional material to keep faster learners busy.

For educators who are working in a cohort-paced environment, I would suggest trying to incorporate elements of MBR into your training. Going full MBR in one swell foop is hard, but experimenting and moving in that direction gradually is quite worthwhile.
