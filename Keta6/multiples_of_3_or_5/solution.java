public class Solution {

  
  public int solution(int number) {
     
    //TODO: Code stuff here
     int sum = 0;                           // neutral variable
    for (int i = 1; i < number; i++) {      //loop definition
        if (i % 3 == 0 || i % 5 == 0) {     //test for compatibility
            sum += i;                       //what schould the program do?
        }
    }
    return sum;                             //return statemant

  }
}