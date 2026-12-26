public class Kata
    {
        public static int opposite(int number)
        {
            // your code here
          if (number>0){            //proving if higer than 0
            return -number;         //yes? return negativ number
          } else if (number<0){     //else proving if lover than 0
            int sum = number * -1;  //to get positiv -> negativ number mutiply by -1 is positiv nummber
            return sum;             //yes? return the posit number
          }else {                   //if none of them ->
            return 0;               //Return 0 becouse its nt smaler and not bigger than 0 
          }
          
        }
    }