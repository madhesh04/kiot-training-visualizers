// Question board. Each row: q = question, c = code (optional), o = options with the CORRECT one first
// (the page shuffles them), e = explanation shown afterwards. Six per category, easy to hard.
const CATS = [
{name:'Classes & objects', qs:[
 {q:'Where does the object created by new Student() live?', o:['Heap','Stack','CPU register','The .class file'], e:'Objects live on the heap. The local reference variable that points to it lives on the stack.'},
 {q:'Inside an instance method, what does this refer to?', o:['The current object','The parent class','The main method','The class file'], e:'this is a reference to the object the method was called on.'},
 {q:'What is printed?', c:`class Bus {
  static int count = 0;
  Bus() { count++; }
}
// main
new Bus(); new Bus(); new Bus();
System.out.println(Bus.count);`, o:['3','1','0','Compile error'], e:'count is static, so all three objects share one copy and each constructor call adds 1.'},
 {q:'What is printed?', c:`class Box { int n; }
// main
Box a = new Box();
a.n = 5;
Box b = a;
b.n = 9;
System.out.println(a.n);`, o:['9','5','0','Compile error'], e:'b = a copies the reference, not the object. Both variables point to the same Box on the heap.'},
 {q:'What is printed?', c:`class Student {
  String name;
  void setName(String name) { name = name; }
}
// main
Student s = new Student();
s.setName("Ravi");
System.out.println(s.name);`, o:['null','Ravi','An empty line','Compile error'], e:'The parameter is assigned to itself, so the field stays null. The fix is this.name = name;'},
 {q:'What happens here?', c:`class Test {
  int x = 7;
  static void show() {
    System.out.println(x);
  }
}
// main
Test.show();`, o:['Compile error','Prints 7','Prints 0','Prints null'], e:'A static method has no this, so it cannot use the instance variable x directly.'}
]},
{name:'Constructors', qs:[
 {q:'Which statement about a constructor is true?', o:['It has the class name and no return type','It must return void','It must be static','It can have any name'], e:'Same name as the class, no return type, and it runs when an object is created.'},
 {q:'You write no constructor in your class. What does Java do?', o:['Adds a default no-argument constructor','Refuses to compile','Adds a copy constructor','Makes the class abstract'], e:'The compiler adds one only when you have written none yourself.'},
 {q:'What does new Pen(); print?', c:`class Pen {
  Pen() {
    this(5);
    System.out.print("A ");
  }
  Pen(int x) {
    System.out.print("B ");
  }
}`, o:['B A','A B','A','B'], e:'this(5) runs the int constructor first, which prints B. Control then returns and prints A.'},
 {q:'What happens here?', c:`class Car {
  Car(String model) { }
}
// main
Car c = new Car();`, o:['Compile error','Runs with model = null','NullPointerException','Prints an empty line'], e:'Once you write any constructor, the default one is no longer added, so Car() does not exist.'},
 {q:'What is printed?', c:`class Point {
  int x;
  Point(int x)   { this.x = x; }
  Point(Point p) { x = p.x; }
}
// main
Point a = new Point(4);
Point b = new Point(a);
a.x = 10;
System.out.println(b.x);`, o:['4','10','0','Compile error'], e:'The copy constructor makes a separate object, so changing a afterwards does not touch b.'},
 {q:'What does new Dog(); print?', c:`class Dog {
  void Dog() {
    System.out.println("Woof");
  }
}`, o:['Nothing','Woof','Compile error','null'], e:'void makes it an ordinary method that happens to be called Dog. Java still adds a default constructor, which prints nothing.'}
]},
{name:'Encapsulation', qs:[
 {q:'A private field can be accessed directly from where?', o:['Only inside its own class','Anywhere in the package','Any subclass','Anywhere in the project'], e:'private is the tightest access level: the same class only.'},
 {q:'How should another class read a private field?', o:['Through a public getter','By using super','By importing it','By making the class static'], e:'Keep data private and expose controlled access through getters and setters.'},
 {q:'What is printed?', c:`class Exam {
  private int mark;
  void setMark(int m) {
    if (m >= 0 && m <= 100) mark = m;
  }
  int getMark() { return mark; }
}
// main
Exam e = new Exam();
e.setMark(80);
e.setMark(150);
System.out.println(e.getMark());`, o:['80','150','100','0'], e:'150 fails the validation, so the setter ignores it and the old value stays.'},
 {q:'A field has no access modifier at all. Who can access it?', o:['Classes in the same package','Everyone','Only its own class','Only its subclasses'], e:'No modifier means default (package-private) access.'},
 {q:'Which order goes from most restricted to least restricted?', o:['private, default, protected, public','private, protected, default, public','default, private, protected, public','public, protected, default, private'], e:'protected is wider than default because it adds subclasses in other packages.'},
 {q:'What is printed?', c:`class Account {
  private int bal;
  Account(int bal) { setBal(bal); }
  void setBal(int bal) {
    if (bal < 0) bal = 0;
    this.bal = bal;
  }
  int getBal() { return bal; }
}
// main
System.out.println(new Account(-5).getBal());`, o:['0','-5','5','Compile error'], e:'The constructor reuses the setter, so the validation also protects new objects.'}
]},
{name:'Inheritance', qs:[
 {q:'Which keyword makes one class inherit another?', o:['extends','implements','inherits','super'], e:'class Dog extends Animal { }'},
 {q:'Which type of inheritance does Java not allow with classes?', o:['Multiple','Single','Multilevel','Hierarchical'], e:'Two parents could supply the same method (the diamond problem), so a class can extend only one class.'},
 {q:'What does new C(); print?', c:`class A { A() { System.out.print("A "); } }
class B extends A { B() { System.out.print("B "); } }
class C extends B { C() { System.out.print("C "); } }`, o:['A B C','C B A','C','A C'], e:'Each constructor calls its parent first, so they finish from the top of the family down.'},
 {q:'What does new Child().show(); print?', c:`class Parent { String name = "P"; }
class Child extends Parent {
  String name = "C";
  void show() {
    System.out.println(name + " " + super.name);
  }
}`, o:['C P','P C','C C','P P'], e:'name is the child field. super.name reaches the hidden parent field.'},
 {q:'What happens with new Dog(); ?', c:`class Animal {
  Animal(String n) { }
}
class Dog extends Animal {
  Dog() { System.out.println("dog"); }
}`, o:['Compile error','Prints dog','Prints nothing','Runtime exception'], e:'Dog() silently calls super(), but Animal has no no-argument constructor. The fix is super("Rex");'},
 {q:'What does new B(); print?', c:`class A {
  A() { show(); }
  void show() { System.out.println("A"); }
}
class B extends A {
  int v = 5;
  void show() { System.out.println("B" + v); }
}`, o:['B0','B5','A','Compile error'], e:'A() runs before v = 5 is set, and it calls the overridden show(), so v is still 0.'}
]},
{name:'Polymorphism', qs:[
 {q:'Same method name, different parameter list, same class. What is this called?', o:['Overloading','Overriding','Upcasting','Encapsulation'], e:'Overloading is compile-time polymorphism. The compiler picks the method from the arguments.'},
 {q:'What is Animal a = new Dog(); an example of?', o:['Upcasting','Downcasting','Overloading','Copying'], e:'A child object held in a parent reference is upcasting. It needs no cast.'},
 {q:'What is printed?', c:`class Animal {
  void sound() { System.out.println("..."); }
}
class Cat extends Animal {
  @Override
  void sound() { System.out.println("Meow"); }
}
// main
Animal a = new Cat();
a.sound();`, o:['Meow','...','Both lines','Compile error'], e:'Dynamic method dispatch: at run time the actual object (Cat) decides which method runs.'},
 {q:"What does f('A'); print?", c:`static void f(int x) {
  System.out.println("int");
}
static void f(double x) {
  System.out.println("double");
}`, o:['int','double','char','Compile error'], e:'char widens to int before double, so f(int) is the closest match.'},
 {q:'What is printed?', c:`class A { int x = 1; }
class B extends A { int x = 2; }
// main
A a = new B();
System.out.println(a.x);`, o:['1','2','3','Compile error'], e:'Fields are not overridden. The reference type (A) decides which field you get.'},
 {q:'What is printed?', c:`class A {
  static void f() { System.out.println("A"); }
}
class B extends A {
  static void f() { System.out.println("B"); }
}
// main
A a = new B();
a.f();`, o:['A','B','Both lines','Compile error'], e:'Static methods are hidden, not overridden. The reference type (A) decides.'}
]},
{name:'Bug hunt', qs:[
 {q:'This does not compile. What is the right fix?', c:`class Student {
  private int age;
  public void setAge(int a) { age = a; }
}
// in another class
Student s = new Student();
s.age = 20;`, o:['Call s.setAge(20)','Write this.age = 20','Make Student final','Remove new'], e:'age is private, so other classes must go through the public setter.'},
 {q:'Why does this not compile?', c:`class A {
  final void run() { }
}
class B extends A {
  void run() { }
}`, o:['A final method cannot be overridden','B needs a constructor','run() must return a value','A must be abstract'], e:'final on a method blocks overriding. On a class it blocks inheritance.'},
 {q:'Why does @Override give an error here?', c:`class A {
  void show() { }
}
class B extends A {
  @Override
  void show(int x) { }
}`, o:['The parent has no show(int)','@Override needs public','B must call super','show is a reserved word'], e:'A different parameter list is overloading, so nothing is overridden. @Override catches exactly this mistake.'},
 {q:'What is wrong with this class?', c:`class A { }
class B { }
class C extends A, B { }`, o:['A class can extend only one class','A and B are empty','C needs a constructor','extends must be implements'], e:'Extend one class and use interfaces for the rest.'},
 {q:'How do you make the last line compile?', c:`class A { }
class B extends A {
  void play() { System.out.println("play"); }
}
// main
A a = new B();
a.play();`, o:['((B) a).play()','super.play()','(A) a.play()','a.play(B)'], e:'The compiler looks only at the reference type A, which has no play(). Downcast to B first.'},
 {q:'Why does this not compile?', c:`class A {
  public void go() { }
}
class B extends A {
  void go() { }
}`, o:['B reduces the access of go()','go() is overloaded','B must be public','A.go() must be final'], e:'An overriding method cannot have weaker access. Make go() public in B as well.'}
]}
];
const FINALS = [
 {q:'What is printed?', c:`class A {
  void show(double d) { System.out.println("A"); }
}
class B extends A {
  void show(int i) { System.out.println("B"); }
}
// main
A a = new B();
a.show(5);`, o:['A','B','Both lines','Compile error'], e:'show(int) overloads, it does not override. Through an A reference the compiler sees only show(double), and 5 widens to 5.0.'},
 {q:'What does new B(); print?', c:`class A {
  A()      { System.out.print("1 "); }
  A(int x) { this(); System.out.print("2 "); }
}
class B extends A {
  B() { super(5); System.out.print("3 "); }
}`, o:['1 2 3','2 1 3','3 2 1','2 3'], e:'super(5) goes to A(int), which first goes to A(). So 1, then 2, then 3.'}
];
