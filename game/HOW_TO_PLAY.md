# Java monster league: how to run the game

A team quiz for the projector, covering classes and objects, constructors, encapsulation, inheritance and polymorphism. The trainer runs everything from one computer. Students need only paper for the final question.

**Allow 45 to 60 minutes.** You do not have to clear the board: start the final wager whenever time is nearly up.

## Before class

1. Open the game at `/game/` on your deployed site, in the browser you will use in class.
2. Press **Class list** and load your students (step 1 below). The page starts with sample names.
3. Play one trial question and check the sound on the lab speakers.
4. Press **Marks**, then **New game** to clear the trial.
5. Press **Full screen**. If it is blocked, press F11.

> **Student names are private.** This repository and its site are public, so real names and roll numbers are not stored here. The list you load stays in your browser only. Do not commit it.

## 1. Load the class list

![Class list window](screenshots/02-class-list.png)

Press **Class list**, then paste the names or choose **Open a file** (.txt or .csv). Use one student per line:

```
001, Student name
002, Student name
```

Put stronger students first. The game deals students out in that order, so every team gets a similar mix. Press **Use this list**. This also starts a new game, so load the list before you play.

## 2. Check the teams

![Teams screen](screenshots/01-teams.png)

| To do this | Do this |
|---|---|
| Mark a student absent | Tap the name. Tap again to bring them back |
| Rename a team | Type over the team name |
| Change the number of teams | Use the **Teams** menu (5 to 9) |
| Mix the teams again | Press **Shuffle teams** |
| Move one student | Press **Move a student**, tap the name, then tap the new team |

Shuffling and changing the number of teams are locked once the game starts. Press **Start the game** and a random team goes first.

## 3. Pick a tile

![Question board](screenshots/03-board.png)

The team named above the board picks a topic and a value. Higher values are harder. Four tiles are secretly **golden** and count double.

## 4. Ask the question

![Question screen](screenshots/04-question.png)

- The game spins and picks who answers. It favours students who have answered least. Press **Pick someone else** if needed.
- The clock gives 60 seconds for code questions and 30 for the rest. **Stop the clock** pauses it.
- Click the option the student says, or press **A, B, C or D** on the keyboard.
- When time runs out, the game waits for you. Take an answer or press **No answer**.

Each team can use each power-up once per game:

| Power-up | What it does |
|---|---|
| **Double or lose** | Doubles the points. A wrong answer loses the tile's normal value |
| **Remove two** | Crosses out two wrong options |
| **30 more seconds** | Adds 30 seconds |

## 5. Correct answer

![Correct answer](screenshots/05-correct.png)

The team gets the points and the explanation appears. If the student explains the answer well, press the **+5** button. Then press **Next team**.

A team that answers correctly on two or more of its turns in a row is **on fire** and gets 10 extra points each time.

## 6. Wrong answer: steal

![Steal screen](screenshots/06-steal.png)

Tap the first team to raise a hand. They get 20 seconds, and a correct steal earns half the points. If nobody wants it, press **No steal, show answer**. The turn order does not change after a steal.

## 7. Final wager

![Final wager](screenshots/07-wager.png)

1. Press **Final wager** on the board.
2. Enter each team's bet, up to its full score.
3. Press **Show the question**. Teams write one letter on paper and hold it up together.
4. Press **Reveal the answer**, tick every team that got it right, then press **Go to the podium**.

![Final answer](screenshots/08-final-answer.png)

Teams that were right win their bet. The others lose it.

## 8. Podium and marks

![Podium](screenshots/09-podium.png)

![Student marks](screenshots/10-marks.png)

- **Download CSV** saves the marks. It opens in Excel or Google Sheets.
- **Copy for Sheets** copies the same table so you can paste it.
- **New game** resets the scores and keeps the teams. Download the marks first.

**Own points** are what the student earned by answering, plus any explanation bonus. **Team score** also includes hot streaks, the final wager and your adjustments. The board has 36 questions, so in a large class some students will not get a turn. Treat the marks as a bonus, not a test score.

## Fixing problems

| Problem | Fix |
|---|---|
| Clicked the wrong thing | Press **Undo**. It works during a question too |
| Need to correct a score | Tap that team's tower, then +5, +10, -5 or -10 |
| Wrong team's turn | Tap the right team's tower, then **Make it their turn** |
| Page was closed or refreshed | Open it again in the same browser. The game continues |
| Names are missing on another computer | Load the class list there. Nothing is shared between computers |
| No sound | Check the **Sound on** button and the computer volume |

## Changing the questions

All questions are in [`questions.js`](questions.js), six per topic from easy to hard. Put the correct option **first** in each list: the page shuffles them. This file is public, so students who look for it can read the answers. Change some questions if you reuse the game.

## Putting it online

The game is plain HTML with no build step. Merge the branch into `main` and deploy the repository as usual. It appears at `/game/`. It is not linked from the site's home page, so share the address only when you want to.
