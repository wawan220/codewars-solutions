public class Kata
 {
  public static int squareSum(int[] n)
  { 
   //Your Code
    
    int sum = 0;                              //create an independent varible sum
    for( int i = 0; i < n.length; i++) {      //do a for loop
        sum += n[i] * n[i];                   //what schould happen? -> sum= sum+(n[o place i] * n[on place i])
    }
    return sum;                               //return statement

  }
 }