class Solution {
   public:
    int findMaxConsecutiveOnes(vector<int>& nums) {
        int res = 0;
        for(size_t i = 0; i < nums.size(); i++) {
            int curr_max = 0;
            for(size_t j = i; j < nums.size(); j++ ){
                if(nums[j] == 0) break;
                curr_max++;
            }
            res = max(res,curr_max);
        }
        return res;
    }
};
