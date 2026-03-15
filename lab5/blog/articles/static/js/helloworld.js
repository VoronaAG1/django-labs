var groupmates = [
    {
        "name": "Дмитрий",
        "group": "2251",
        "age": 19,
        "marks": [5, 4, 5, 4, 5]
    },
    {
        "name": "Екатерина",
        "group": "2251",
        "age": 18,
        "marks": [4, 5, 4, 5, 4]
    },
    {
        "name": "Артем",
        "group": "2252",
        "age": 20,
        "marks": [3, 4, 3, 4, 5]
    },
    {
        "name": "София",
        "group": "2252",
        "age": 19,
        "marks": [5, 5, 5, 5, 5]
    },
    {
        "name": "Максим",
        "group": "2257",
        "age": 20,
        "marks": [4, 3, 4, 3, 4]
    },
    {
        "name": "Алина",
        "group": "2257",
        "age": 19,
        "marks": [5, 4, 5, 4, 4]
    }
];

console.log(groupmates);

var rpad = function(str, length) {
    str = str.toString();
    while (str.length < length) str = str + ' ';
    return str;
};

var printStudents = function(students) {
    console.log(
        rpad("Имя студента", 15),
        rpad("Группа", 8),
        rpad("Возраст", 8),
        rpad("Оценки", 20)
    );
    for (var i = 0; i < students.length; i++) {
        console.log(
            rpad(students[i]['name'], 15),
            rpad(students[i]['group'], 8),
            rpad(students[i]['age'], 8),
            rpad(students[i]['marks'], 20)
        );
    }
    console.log('\n');
};

printStudents(groupmates);

// Функция фильтрации по группе (задание)
var filterByGroup = function(students, group) {
    var filtered = [];
    for (var i = 0; i < students.length; i++) {
        if (students[i]['group'] === group) {
            filtered.push(students[i]);
        }
    }
    return filtered;
};

console.log("Студенты группы 2251:");
printStudents(filterByGroup(groupmates, "2251"));