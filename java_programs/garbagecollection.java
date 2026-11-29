package java_programs;

public class garbagecollection {
    public static void main(String[]args){
        garbagecollection obj =new garbagecollection();
        garbagecollection obj1=new garbagecollection();
        obj=null;
        obj1=null;
        System.gc();
        System.out.println("garbage collection done");
    }
    
}
