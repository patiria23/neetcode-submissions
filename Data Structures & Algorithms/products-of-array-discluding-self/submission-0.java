class Solution {
    public int[] productExceptSelf(int[] nums) {
        //brute force
        int[] finalArr = new int[nums.length];
        for(int i = 0; i < nums.length; i++) {
            int currProd = 1;
            for(int j = 0; j < nums.length; j++) {
                if(i != j) {
                    currProd = currProd * nums[j];
                }
            }
            finalArr[i] = currProd;
        }

        return finalArr;
    }

    //OPTIMAL SOLUTION IDEAS:
    //1. 
}  
