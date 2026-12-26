public class EvenOrOdd {
  
    public static String even_or_odd(int number) {
        //Place code here
      
        if(number % 2 == 0){    //proving if its devidable by 2
          return "Even";        // if yes than return even
        }else{                  //if proving wasnt devidable by 2
          return "Odd";         //than return Odd
        }
    }
}