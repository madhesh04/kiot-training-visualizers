// Question sets (see SETS at the end). Each row: q = question, c = code (optional), o = options with the CORRECT one first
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
const CATS2 = [
{name:'Overriding & dispatch', qs:[
 {q:'What must an overriding method share with the parent method?', o:['The same name and parameter list','Only the same name','The same body','A different parameter list'], e:'Same name and same parameters. Change the parameters and you have overloaded it instead.'},
 {q:'When does Java choose which overridden method to run?', o:['At run time, from the actual object','At compile time, from the reference type','When the class file is created','It always runs the parent version'], e:'This is dynamic method dispatch: the object decides, not the reference.'},
 {q:'What is printed?', c:`class Shape  { void draw() { System.out.print("Shape "); } }
class Circle extends Shape { void draw() { System.out.print("Circle "); } }
class Square extends Shape { void draw() { System.out.print("Square "); } }
// main
Shape[] all = { new Circle(), new Square(), new Shape() };
for (Shape s : all) s.draw();`, o:['Circle Square Shape','Shape Shape Shape','Shape Square Circle','Compile error'], e:'One loop, three behaviours. Each object runs its own draw().'},
 {q:'What is printed?', c:`class A {
  void hi() { System.out.print("A "); }
}
class B extends A {
  void hi() {
    super.hi();
    System.out.print("B ");
  }
}
// main
A a = new B();
a.hi();`, o:['A B','B A','B','A'], e:'The object is a B, so B.hi() runs. Its first line calls the parent version.'},
 {q:'What is printed?', c:`class A {
  private void msg() { System.out.println("A"); }
  void call() { msg(); }
}
class B extends A {
  void msg() { System.out.println("B"); }
}
// main
new B().call();`, o:['A','B','Both lines','Compile error'], e:'A private method is not inherited, so B.msg() is a new method, not an override. A.call() uses its own msg().'},
 {q:'What is printed?', c:`class A {
  void one() { two(); }
  void two() { System.out.print("A2 "); }
}
class B extends A {
  void two() { System.out.print("B2 "); }
}
class C extends B {
  void one() { super.one(); System.out.print("C1 "); }
}
// main
new C().one();`, o:['B2 C1','A2 C1','C1 B2','A2 B2 C1'], e:'super.one() reaches A.one(), but the two() inside it is still dispatched on the object, so B.two() runs.'}
]},
{name:'Upcasting & final', qs:[
 {q:'What does final on a class mean?', o:['It cannot be extended','It cannot have objects','All its fields are private','It must be abstract'], e:'String is a well-known example of a final class.'},
 {q:'Animal a = new Dog(); Which methods can you call through a?', o:['Only those declared in Animal or its parents','Every method in Dog','Only static methods','None until you cast'], e:'The reference type limits what you can call. The object decides which version runs.'},
 {q:'What happens here?', c:`// main
final int marks = 50;
marks = 60;
System.out.println(marks);`, o:['Compile error','Prints 60','Prints 50','Runtime exception'], e:'A final variable can be assigned only once.'},
 {q:'What is printed?', c:`class Animal { }
class Dog extends Animal { }
class Cat extends Animal { }
// main
Animal a = new Dog();
System.out.println((a instanceof Animal) + " " + (a instanceof Cat));`, o:['true false','true true','false true','false false'], e:'A Dog is an Animal, but it is not a Cat.'},
 {q:'What happens here?', c:`class Animal { }
class Dog extends Animal { }
// main
Animal a = new Animal();
Dog d = (Dog) a;
System.out.println("done");`, o:['ClassCastException at run time','Compile error','Prints done','NullPointerException'], e:'The cast compiles, but the object is a plain Animal. Check with instanceof before downcasting.'},
 {q:'What is printed?', c:`class Box { int n = 1; }
// main
final Box b = new Box();
b.n = 7;
System.out.println(b.n);`, o:['7','1','Compile error','Runtime exception'], e:'final locks the reference b, not the object. You cannot point b at another Box, but its fields can change.'}
]},
{name:'Abstract classes', qs:[
 {q:'Can you create an object of an abstract class with new?', o:['No, only of a non-abstract subclass','Yes, always','Yes, if it has a constructor','Only inside main'], e:'An abstract class is unfinished on purpose. A concrete subclass completes it.'},
 {q:'What is special about an abstract method?', o:['It has no body','It must be private','It must be static','It can only return void'], e:'It ends with a semicolon. The subclass supplies the body.'},
 {q:'What is printed?', c:`abstract class Shape {
  abstract double area();
  void show() { System.out.println(area()); }
}
class Square extends Shape {
  double side = 4;
  double area() { return side * side; }
}
// main
new Square().show();`, o:['16.0','16','4.0','Compile error'], e:'An abstract class can have normal methods too. show() calls the area() that Square supplies, which returns a double.'},
 {q:'What is printed?', c:`abstract class Vehicle {
  Vehicle() { System.out.print("Vehicle "); }
}
class Car extends Vehicle {
  Car() { System.out.print("Car "); }
}
// main
new Car();`, o:['Vehicle Car','Car','Car Vehicle','Compile error'], e:'Abstract classes can have constructors. They run when a subclass object is created.'},
 {q:'What is printed?', c:`abstract class Game {
  final void play() {
    start();
    System.out.print("play ");
    end();
  }
  abstract void start();
  void end() { System.out.print("end "); }
}
class Chess extends Game {
  void start() { System.out.print("board "); }
  void end()   { System.out.print("mate "); }
}
// main
new Chess().play();`, o:['board play mate','board play end','play board mate','Compile error'], e:'Template-style design: the parent fixes the order of steps and the child fills them in.'},
 {q:'What happens here?', c:`abstract class A { abstract void f(); }
abstract class B extends A { }
class C extends B {
  void f() { System.out.println("C"); }
}
// main
A a = new C();
a.f();`, o:['Prints C','Compile error in B','Compile error in main','Prints nothing'], e:'B is abstract, so it may leave f() unfinished. The first concrete class, C, must implement it.'}
]},
{name:'Interfaces', qs:[
 {q:'Which keyword does a class use to take on an interface?', o:['implements','extends','interface','import'], e:'class Duck implements Swim { }. One interface extends another interface.'},
 {q:'A field declared in an interface is always what?', o:['public static final','private','protected and static','An instance variable'], e:'Interface fields are constants, even if you do not write the keywords.'},
 {q:'What is printed?', c:`interface Greet {
  default void hi() { System.out.println("Hello"); }
}
class Person implements Greet { }
// main
new Person().hi();`, o:['Hello','null','Nothing','Compile error'], e:'A default method comes with a body, so the class does not have to write it.'},
 {q:'What is printed?', c:`interface Fly  { void fly(); }
interface Swim { void swim(); }
class Duck implements Fly, Swim {
  public void fly()  { System.out.print("fly "); }
  public void swim() { System.out.print("swim "); }
}
// main
Duck d = new Duck();
d.fly();
d.swim();`, o:['fly swim','swim fly','fly','Compile error'], e:'A class extends only one class but can implement many interfaces.'},
 {q:'What happens here?', c:`interface Tool {
  static void info() { System.out.println("Tool"); }
}
class Pen implements Tool { }
// main
Pen.info();`, o:['Compile error','Prints Tool','Prints Pen','Prints nothing'], e:'Static interface methods are not inherited. Call it as Tool.info().'},
 {q:'What is printed?', c:`interface A { default void f() { System.out.print("A "); } }
interface B { default void f() { System.out.print("B "); } }
class C implements A, B {
  public void f() {
    A.super.f();
    System.out.print("C ");
  }
}
// main
new C().f();`, o:['A C','A B C','C','Compile error'], e:'Both interfaces offer f(), so C must override it. A.super.f() picks the version from A.'}
]},
{name:'Comparable & lambda', qs:[
 {q:'Which method must a class write for Comparable?', o:['compareTo','compare','equals','sort'], e:'Comparable has compareTo(other). Comparator has compare(a, b).'},
 {q:'How many abstract methods does a functional interface have?', o:['Exactly one','None','Exactly two','Any number'], e:'One abstract method, so a lambda knows which method it is writing. Default and static methods do not count.'},
 {q:'What is printed?', c:`interface Calc { int run(int a, int b); }
// main
Calc c = (a, b) -> a * b;
System.out.println(c.run(3, 4));`, o:['12','7','34','Compile error'], e:'The lambda supplies the body of run().'},
 {q:'What is printed?', c:`// main
Integer[] a = {5, 2, 9};
Arrays.sort(a, (x, y) -> y - x);
System.out.println(Arrays.toString(a));`, o:['[9, 5, 2]','[2, 5, 9]','[5, 2, 9]','Compile error'], e:'y - x reverses the usual order, so the largest comes first.'},
 {q:'What is printed?', c:`class Student implements Comparable<Student> {
  int mark;
  Student(int m) { mark = m; }
  public int compareTo(Student o) { return mark - o.mark; }
}
// main
Student a = new Student(60), b = new Student(75);
System.out.println(a.compareTo(b));`, o:['-15','15','-1','false'], e:'60 - 75 is -15. A negative result means a comes before b.'},
 {q:'What is printed?', c:`// main
String[] w = {"kiwi", "fig", "banana"};
Arrays.sort(w, (a, b) -> a.length() - b.length());
System.out.println(w[0] + " " + w[2]);`, o:['fig banana','banana kiwi','kiwi banana','banana fig'], e:'The comparator sorts by length: fig, kiwi, banana.'}
]},
{name:'Bug hunt', qs:[
 {q:'This does not compile. What is the right fix?', c:`abstract class Shape {
  abstract void draw();
}
// main
Shape s = new Shape();`, o:['Create an object of a subclass that writes draw()','Make s final','Add a constructor to Shape','Call super() first'], e:'You cannot create an object of an abstract class, but a Shape reference to a subclass object is fine.'},
 {q:'Why does this not compile?', c:`abstract class A {
  abstract void f();
}
class B extends A { }`, o:['B must implement f() or be abstract','A needs a constructor','f() must be public','extends must be implements'], e:'A concrete class has to finish every abstract method it inherits.'},
 {q:'Why does this not compile?', c:`interface Printable {
  void print();
}
class Doc implements Printable {
  void print() { }
}`, o:['print() must be public in Doc','Printable needs a constructor','print() needs a return value','Doc must be abstract'], e:'Interface methods are public, and an implementation cannot have weaker access.'},
 {q:'Why does this not compile?', c:`class Account {
  abstract void open();
}`, o:['Account must be declared abstract','open() must be static','open() must be private','Account must be final'], e:'A class with even one abstract method must itself be abstract.'},
 {q:'Why does this not compile?', c:`abstract class A {
  abstract void f() { }
}`, o:['An abstract method cannot have a body','A must be an interface','f() must return a value','A must not have methods'], e:'Even empty braces count as a body. End the line with a semicolon.'},
 {q:'Why does this lambda not compile?', c:`interface Op {
  int add(int a, int b);
  int sub(int a, int b);
}
// main
Op o = (a, b) -> a + b;`, o:['Op has two abstract methods','a and b need types','A lambda needs return','Op must be a class'], e:'A lambda works only with a functional interface, which has exactly one abstract method.'}
]}
];
const FINALS2 = [
 {q:'What is printed?', c:`abstract class A {
  A() { init(); }
  abstract void init();
}
class B extends A {
  String s = "B";
  void init() { System.out.print(s + " "); }
}
// main
B b = new B();
b.init();`, o:['null B','B B','B','Compile error'], e:'A() runs before s is set, and it calls the overridden init(), so the first value is null. By the second call s is "B".'},
 {q:'What is printed?', c:`interface I {
  default void f() { System.out.println("I"); }
}
class P {
  public void f() { System.out.println("P"); }
}
class C extends P implements I { }
// main
new C().f();`, o:['P','I','Both lines','Compile error'], e:'When a class and an interface both supply a method, the class wins.'}
];
// The question sets offered in the game. The last one is chosen first. Each needs six topics of six questions.
const SETS = [
 {name:'OOPs to Polymorphism', cats:CATS, finals:FINALS},
 {name:'Overriding, Abstraction & Interface', cats:CATS2, finals:FINALS2}
];
