public class Kata {
    public static int quarterOf(int month) {
        // Your code here
      
       switch (month) {       //month is given as integer
          case 1:             //cases if month isone of these
           case 2:
           case 3:
             return 1;        // if yes return 1 = first quarter of the year
          //break;             //--- i doant know why it didnt know the break statement---
           case 4:            //repead controll of the month if not one of the above
           case 5:
           case 6:
             return 2;
          //break;
           case 7:
           case 8:
           case 9:
             return 3;
          //break;
            
      default:
           return 4;
        //break;
      }
    }
}