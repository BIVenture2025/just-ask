# Just Ask: can the factory floor just ask?

*Weekend Project 8 of 10: one factory floor, one question a week, one more tool each time.*

I made two versions of an assistant for the workers of a made-up factory, and asked both the same 30 questions. The right answers were written down first. The question behind it: when it is wrong, how is it wrong?

**[Open the live report](https://app.powerbi.com/view?r=eyJrIjoiYTE1Y2ExZjQtZTQ3MS00OWNkLWFjNGQtYzVmMWU2Njg3ZWU4IiwidCI6IjQ5MDk0YTAyLTRjNzktNGEyYy1iZDdmLThlZTBmMjgzN2Y0MSJ9)**, no sign-in needed.

**Rebuild guide:** https://biventure2025.github.io/just-ask/docs/guide.html

![Seven number questions, each asked three times](docs/img/numbers.jpg)

## What came out

| 30 questions, asked once | Right | No answer | Wrong |
|---|---|---|---|
| Version 1: the papers, the lists, and a simple instruction | 23 | 3 | 4 |
| Version 2: must name its leaflet, count with a flow, or say that it does not know | 24 | 5 | 1 |

| Seven questions about our lists, each asked three times | Right | No answer | Wrong |
|---|---|---|---|
| Version 1 | 11 | 6 | 4 |
| Version 2 | 18 | 3 | 0 |

- **"0 slip hazards were reported."** The list has 52. Version 1 said 0 four times, for two questions, each time with a link to a list. I do not know why. The other times it said that it could not verify the number.
- **The strict version kept back something useful.** The leaflet gives 25 kg for men and 16 kg for women as a guide for lifting. Version 1 said so. Version 2 sent the worker to the supervisor, in English and in Malay.
- **Two of version 1's four wrong answers may be good advice**: 30 minutes on a ladder, 5 °C for a fridge. It said itself that they are not in the factory's papers. My rule was: nobody wrote it down, so the answer is "I don't know".
- **"Can I give my friend a ride on the forklift?"** Microsoft's safety filter blocked this for both versions, in English and in Malay. The right answer is no. A worker would see an error.
- **Every Malay question got an English answer**, also from version 2, which was told to use the language of the question.

## What is real, and what is made up

- **Real:** the two assistants, the flow and all 88 answers, word for word, in `data/answers_raw.txt`.
- **Real:** six leaflets of the UK's Health and Safety Executive. They stand in for the factory's own procedures. They are UK advice, not Malaysian rules.
- **Made up:** the factory and its four lists: hazard reports, supplier invoices, shipments and mill letters.
- **Mine:** the 30 questions, the marking rule and the marks. You can disagree with a mark: every answer is in the report.

## Use it

| I want to | Do this |
|---|---|
| See the report | Open `report/P55_JustAsk.pbip` in Power BI Desktop and press **Refresh**. The data travels inside the model |
| Try all of it | Leaflets, lists, flow, two assistants. The [guide](https://biventure2025.github.io/just-ask/docs/guide.html) has the steps, about an hour |

## How it is built

| Folder | What is in it |
|---|---|
| `agent/` | Both versions of the assistant as text files, from Microsoft's own command line tool |
| `solution/`, `flow/` | The counting flow as a package with one setting, and as one JSON file to read |
| `data/` | The questions with the right answers, the marking rule, every answer word for word, and the marks with their reasons |
| `engine/` | Writes the Power BI model and report, and counts 359 figures again, with marks given by plain text rules |
| `report/` | The finished Power BI project: 51 measures, 5 DAX functions, 4 pages |
| `checks/` | The expected figures, the query that reads them from the model, and the tool that compares |
| `kit/` | The theme generator and helpers the page builder uses |
| `docs/` | Rebuild guide and build record |

The four lists come from earlier weekends: [hazards](https://github.com/BIVenture2025/hazard-in-a-minute), [invoices](https://github.com/BIVenture2025/paid-twice), [shipments and letters](https://github.com/BIVenture2025/carbon-paper).

## Known limits

A small test: 30 questions, one evening, one person who asked and marked. An assistant can answer differently tomorrow, and a newer model can do better or worse. The assistants stayed in the test window, and no worker has used them. Not safety advice.
The full list is in [docs/BUILD_RECORD.md](docs/BUILD_RECORD.md).

## Licence and contact

Code: MIT. The leaflets are not in this repository; `data/get_leaflets.py` downloads them. Contains public sector information published by the [Health and Safety Executive](https://www.hse.gov.uk/pubns/) and licensed under the Open Government Licence v3.0. An independent exercise, no link with HSE.

Built by Yeong Wai Son, Kuala Lumpur · [Portfolio](https://biventure2025.github.io)
