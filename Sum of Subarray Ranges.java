class Solution {
    public int subarrayRanges(int[] arr) {
        int n = arr.length;
        long sumMax = 0;
        long sumMin = 0;
        int[] stack = new int[n];
        int top;
        top = -1;
        for (int i = 0; i <= n; i++) {
            while (top >= 0 && (i == n || arr[stack[top]] < arr[i])) {
                int mid = stack[top--];
                int left = (top >= 0) ? stack[top] : -1;
                int right = i;
                long count = (long)(mid - left) * (right - mid);
                sumMax += count * arr[mid];
            }
            if (i < n) {
                stack[++top] = i;
            }
        }
        top = -1;
        for (int i = 0; i <= n; i++) {
            while (top >= 0 && (i == n || arr[stack[top]] > arr[i])) {
                int mid = stack[top--];
                int left = (top >= 0) ? stack[top] : -1;
                int right = i;
                long count = (long)(mid - left) * (right - mid);
                sumMin += count * arr[mid];
            }
            if (i < n) {
                stack[++top] = i;
            }
        }
        return (int)(sumMax - sumMin);
    }
}
