class Solution {
    public int[] twoSum(int[] nums, int target) {
        //idea: nested for loop through all the options till you
        //get target

        //idea 2: 

        Map<Integer, Integer> map = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int diff = target - nums[i];
            if (map.containsKey(diff)) {
                return new int[]{map.get(diff), i};
            }
            map.put(nums[i], i);
        }

        return new int[0];
    }
}
