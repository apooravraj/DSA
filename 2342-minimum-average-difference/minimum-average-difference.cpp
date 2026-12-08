class Solution {
public:
    int minimumAverageDifference(vector<int>& nums) {
        int n = nums.size();

        long long totalSum = 0;
        long long currSum = 0;
        long long minAvgDiff = LLONG_MAX;

        int ans = 0;

        for (int num : nums) {
            totalSum += num;
        }

        for (int i = 0; i < n; i++) {
            currSum += nums[i];

            long long avg1 = currSum / (i + 1);

            long long avg2 = (n - i - 1) == 0
                ? 0
                : (totalSum - currSum) / (n - i - 1);

            long long diff = abs(avg1 - avg2);

            if (diff < minAvgDiff) {
                minAvgDiff = diff;
                ans = i;
            }
        }

        return ans;
    }
};