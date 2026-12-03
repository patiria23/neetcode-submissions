class Solution {
    public List<List<String>> groupAnagrams(String[] strs) {
        //1. put every single word in a hashmap and compare it to all hashmaps in 
        //the list of hashmaps

        //2. count the number of each letter and store it 

        Map<String, List<String>> res = new HashMap<>();

        for(String s: strs) {
            int[] count = new int[26];
            for(char c : s.toCharArray()) {
                //using this to find the index to update
                count[c - 'a']++;
            }

            String key = Arrays.toString(count);
            res.putIfAbsent(key, new ArrayList<>());
            res.get(key).add(s);
        }

        return new ArrayList<>(res.values());
    }
}
