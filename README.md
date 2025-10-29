# goit-algo2-hw-10

## Class Schedule Using Greedy Algorithm

This project implements a greedy algorithm to solve the set cover problem for creating a university class schedule. The goal is to assign teachers to subjects while minimizing the number of teachers needed to cover all subjects.

## Problem Description

Given a set of subjects and a list of teachers with their capabilities, the program uses a greedy algorithm to:
- Cover all required subjects with the minimum number of teachers
- Prioritize teachers who can cover the most uncovered subjects
- Use age as a tiebreaker (younger teachers are preferred when coverage is equal)

### Subjects
- Математика (Mathematics)
- Фізика (Physics)
- Хімія (Chemistry)
- Інформатика (Computer Science)
- Біологія (Biology)

### Teachers
1. Олександр Іваненко, 45 years - Математика, Фізика
2. Марія Петренко, 38 years - Хімія
3. Сергій Коваленко, 50 years - Інформатика, Математика
4. Наталія Шевченко, 29 years - Біологія, Хімія
5. Дмитро Бондаренко, 35 years - Фізика, Інформатика
6. Олена Гриценко, 42 years - Біологія

## Files

- **schedule.py** - Main program with Teacher class and create_schedule() function
- **test_schedule.py** - Test cases demonstrating successful and unsuccessful scenarios
- **README_SOLUTION.md** - Detailed solution documentation

## Usage

Run the main program:
```bash
python schedule.py
```

Run tests:
```bash
python test_schedule.py
```

## Requirements

- Python 3.x
- No external dependencies required

## Algorithm

The greedy algorithm works as follows:
1. Start with all subjects as uncovered
2. While there are uncovered subjects:
   - Select the teacher who can cover the most uncovered subjects
   - If there's a tie, select the youngest teacher
   - Assign those subjects to the selected teacher
   - Mark those subjects as covered
3. If no teacher can cover remaining subjects, report failure

## Results

The algorithm successfully covers all 5 subjects using only 3 out of 6 available teachers:
- Наталія Шевченко (29 years) - Біологія, Хімія
- Дмитро Бондаренко (35 years) - Фізика, Інформатика
- Олександр Іваненко (45 years) - Математика