package java_programs;

public class thisdemo {
    int number;
    thisdemo(int number){
        this.number=number;
    }
    void display(){
        System.out.println("enter number"+number);
    }
    public static void main(String[]args){
        thisdemo obj=new thisdemo(100);
        obj.display();
    }

}
