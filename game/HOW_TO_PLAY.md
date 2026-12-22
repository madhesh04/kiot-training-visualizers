# Java Hero League: how to run the game

A comic-book team quiz for the projector. Each team fights with its own hero. It covers classes and objects, constructors, encapsulation, inheritance, polymorphism, abstraction and interfaces. The trainer runs everything from one computer. Students need only paper for the final question.

**Allow 45 to 60 minutes.** You do not have to clear the board: start the final showdown whenever time is nearly up.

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

## 2. Choose the questions and check the teams

On the **Heroes** screen, pick a set under **Questions**. Each set fills the whole board: 36 questions plus 2 for the final showdown.

| Question set | Topics on the board |
|---|---|
| **OOPs to Polymorphism** | Classes & objects, Constructors, Encapsulation, Inheritance, Polymorphism, Bug hunt |
| **Overriding, Abstraction & Interface** | Overriding & dispatch, Upcasting & final, Abstract classes, Interfaces, Comparable & lambda, Bug hunt |

You can change the set until the battle starts. **New game** keeps the set you used last.

![Hero line-up and teams](screenshots/01-heroes.png)

| Team | Hero | Power (a Java idea) |
|---|---|---|
| Heap Heroes | Heap Titan | Stores every object made with new |
| Static Strikers | Miss Constant | One copy, shared by all objects |
| Super Callers | Loudhail | Calls the parent with super |
| Final Bosses | The Final Word | Cannot be overridden |
| Private Eyes | Agent Getter | Private data, public getters |
| Override Outlaws | Rewrite | Changes what a method does |
| Constructor Crew | Foreman New | Builds each object right |
| Object Ninjas | Instance | Each object keeps its own values |
| Byte Bandits | Bitsy | Turns code into bytecode |

| To do this | Do this |
|---|---|
| Mark a student absent | Tap the name. Tap again to bring them back |
| Rename a team | Type over the team name |
| Change the number of teams | Use the **Teams** menu (2 to 9) |
| Mix the teams again | Press **Shuffle teams** |
| Move one student | Press **Move a student**, tap the name, then tap the new team |

### Make your own teams

![Custom teams](screenshots/12-custom-teams.png)

1. Press **Custom teams** and choose how many teams you want (2 to 9).
2. Tap a team card to select it, then tap the students to add. Tap a student in a team to take them out.
3. Press **Place the rest randomly** if you want the game to finish the job.
4. Press **Teams are ready**. Students you did not place stay out of the team game but are still on the wheel.

**Back to random teams** undoes your choices and deals new teams.

Custom teams, shuffling and changing the number of teams are locked once the game starts. Press **Start the battle** and a random team goes first.

**Whose turn is it?** The game draws the order at random. In each round every team plays once, the order changes every round, and no team plays twice in a row. With 9 teams, each team gets exactly 4 missions.

## 3. Pick a mission

![Question board](screenshots/03-board.png)

The team named above the board picks a topic and a value. Higher values are harder. Four missions are secretly **golden** and count double. The **Power levels** panel shows every team's score.

## 4. Ask the question

![Question screen](screenshots/04-question.png)

- The game spins and picks who answers. It favours students who have answered least. Press **Pick someone else** if needed.
- The clock gives 60 seconds for code questions and 30 for the rest. **Stop the clock** pauses it.
- Click the option the student says, or press **A, B, C or D** on the keyboard.
- When time runs out, a "Time out!" blast appears and the game waits for you. Take an answer or press **No answer**.

Each team can use each power-up once per game:

| Power-up | What it does |
|---|---|
| **Double or lose** | Doubles the points. A wrong answer loses the tile's normal value |
| **X-ray: remove two** | Crosses out two wrong options |
| **Freeze: 30 seconds** | Adds 30 seconds |

## 5. Correct answer

![Compiled blast](screenshots/05-compiled-blast.png)

The hero leaps, a "Compiled!" blast lands, the team gets the points and the explanation appears. If the student explains the answer well, press the **+5** button. Then press **Next mission**.

A team that answers correctly on two or more of its turns in a row gets a **power surge**: 10 extra points each time.

## 6. Wrong answer: steal

![Steal screen](screenshots/06-steal.png)

The screen shakes with a "Syntax error!" blast. Tap the first team to raise a hand and their hero jumps in. They get 20 seconds, and a correct steal earns half the points. If nobody wants it, press **No steal, show answer**. The turn order does not change after a steal.

## 7. Final showdown

![Final showdown](screenshots/07-wager.png)

1. Press **Final showdown** on the board.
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

**Own points** are what the student earned by answering, plus any explanation bonus and wheel points. **Team score** also includes power surges, the final showdown and your adjustments. The board has 36 questions, so in a large class some students will not get a turn. Treat the marks as a bonus, not a test score.

## Spin the wheel

![The wheel](screenshots/11-wheel.png)

Use the wheel to choose a student, a team or anything else at random. You can open it at any time, even before a game starts.

1. Press **Spin the wheel** at the top.
2. Choose who is on it under **Spin for**.
3. Press **Spin!** and wait for it to stop.
4. Give points, then spin again.

| Spin for | What it does |
|---|---|
| **Whole class** | Every student who is present. Each team gets the same number of turns, in random order |
| **Teams** | Picks a team. You can give it points or, during a game, the next turn on the board |
| **One team only** | Picks a student from that team |
| **My own list** | Type any names or topics, one per line. Points are not recorded |

- **To choose someone yourself,** tap their name in the list under the wheel.
- Nobody repeats until everyone on the wheel has had a turn. **Start over** clears this sooner.
- Absent students are left off. Mark them on the **Heroes** screen.
- Student points go to **Own points** in Marks. Team scores do not change.
- **New game** clears these points too, so download the marks first.

## Fixing problems

| Problem | Fix |
|---|---|
| Clicked the wrong thing | Press **Undo**. It works during a question too |
| Need to correct a score | Tap that team in **Power levels**, then +5, +10, -5 or -10 |
| Wrong team's turn | Tap the right team in **Power levels**, then **Make it their turn** |
| Page was closed or refreshed | Open it again in the same browser. The game continues |
| Names are missing on another computer | Load the class list there. Nothing is shared between computers |
| The effects do not move | The computer has "reduce motion" or "animation effects off" set. Turn animations on in its display settings |
| No sound | Check the **Sound on** button and the computer volume |

## Changing the questions

All questions are in [`questions.js`](questions.js), six per topic from easy to hard. The sets are listed at the end of the file under `SETS`. Put the correct option **first** in each list: the page shuffles them. This file is public, so students who look for it can read the answers. Change some questions if you reuse the game.

## Putting it online

The game is plain HTML with no build step. Pushing to `main` puts it on the site at `/game/`. It is linked from the **Class Games** section of the home page.
