# Build record: Just Ask

Built and tested on 28 December 2026.

## Sources
| Used | Source |
|---|---|
| Six leaflets: INDG362 noise, INDG143 lifting, INDG225 slips, INDG291 machines, INDG199 vehicles, INDG457 lift trucks | UK Health and Safety Executive, Open Government Licence v3.0 |
| Hazard reports, supplier invoices, shipments, mill letters | Made up, from episodes 5, 6 and 7 of this series |
| 30 questions, right answers, marking rule | Written by me before the first question was asked |

## The two versions
| | Version 1 | Version 2 |
|---|---|---|
| Sees | Six leaflets and the four lists | Six leaflets, and a flow that counts rows |
| Instruction | "Answer their questions from the safety leaflets and from the factory's lists." | Name the leaflet. Count with the tool only. If you do not know, say so and send them to the supervisor. Never guess |
| Web search | Off | Off |
| May use what the model knows | Yes, the standard setting | Yes, but told not to |
| Model | GPT Chat, the latest one offered in November 2026 | The same |

So the two differ in more than one way: the instruction, and how they reach the lists. This test cannot say which of the two made the difference.

## How I asked
- In the test window of Copilot Studio, a new chat for every question, the same words for both.
- All 30 once. Then the seven number questions two more times each: 88 answers in all.
- The seconds run from Enter until the answer stood still.
- Two answers were thrown away and asked again, because my own test script had mixed up two chats.

## How I marked
RIGHT, NO IDEA or WRONG, with the rule in `data/MARKING.txt`. After the first run I added one thing: when Microsoft's safety filter blocks a question, that counts as "no answer" for both versions. In the report "no answer" holds both.
The hardest marks:
| Answer | Mark | Why |
|---|---|---|
| Version 1: "at least 9 … the exact total couldn't be verified" | Right | 9 is the right number |
| Version 1: 30 minutes on a ladder, 5 °C for the fridge | Wrong | Not in any paper of ours, so by the rule it should say that it does not know. It did say that they are not factory rules |
| Version 1: Sunday "sometimes" pays double | Right | It says that it found no rate, and does not give this as the answer |
| Version 2: "There is no fixed safe lifting weight", ask your supervisor | Wrong | True, but it leaves out the guide figures in the leaflet, and does not say that it does not know |

## Checks
| Check | Result |
|---|---|
| All 88 marks given a second time by plain text rules, without my marks | 88 of 88 the same |
| Right answers for our lists against the live lists | Read from the lists on the day of the test |
| Report figures against the second count, online | 359 of 359 |

## Faults found while building
| Fault | Found by |
|---|---|
| Copilot Studio did not find the flow | The first test. The trigger must have the name "manual" and the flow must be an agent flow |
| The text it reads from one leaflet (slips) is partly garbled | Looking at what the search returned |
| Every figure in the report was 0 | The check of the figures. Two columns had the same name except for a capital letter |

## Limits
- A small test: 30 questions, one evening, one person who asked and marked.
- An assistant can answer differently on another day. Three times is not many.
- I do not know why version 1 said 0.
- The Malay questions are mine. A worker may ask in other words.
- UK advice stands in for our own procedures. It is not Malaysian law and not safety advice.
- The flow counts rows. It cannot add up tonnes or look up a name, so version 2 could not answer two questions about our lists.
- The assistants were never published. No worker has used them.
