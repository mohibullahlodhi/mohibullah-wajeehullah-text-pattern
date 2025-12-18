#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <cuda_runtime.h>

#define MAX_TEXT_LEN 100000
#define MAX_WORD_LEN 1000

__global__ void findWordKernel(const char* text, const char* word, int textLen, int wordLen,
                              int* positions, int* count) {
    int idx = blockIdx.x * blockDim.x + threadIdx.x;
    if (idx + wordLen > textLen) return;
    
    int match = 1;  // true
    for (int i = 0; i < wordLen; i++) {
        if (text[idx + i] != word[i]) {
            match = 0;  // false
            break;
        }
    }
    
    if (match) {
        int pos = atomicAdd(count, 1);
        positions[pos] = idx;
    }
}

int main(int argc, char* argv[]) {
    char text[MAX_TEXT_LEN];
    char word[MAX_WORD_LEN];
    
    printf("========================================\n");
    printf("CUDA Pattern Detection Engine\n");
    printf("========================================\n\n");
    
    // Take text input
    printf("Paste Your Text Here:\n");
    fgets(text, MAX_TEXT_LEN, stdin);
    
    // Remove newline
    int textLen = strlen(text);
    if (text[textLen - 1] == '\n') {
        text[textLen - 1] = '\0';
        textLen--;
    }
    
    // Take word input
    printf("\nEnter Word to Find:\n");
    fgets(word, MAX_WORD_LEN, stdin);
    
    // Remove newline
    int wordLen = strlen(word);
    if (word[wordLen - 1] == '\n') {
        word[wordLen - 1] = '\0';
        wordLen--;
    }
    
    // Validate input
    if (textLen == 0 || wordLen == 0) {
        printf("Text or word cannot be empty!\n");
        return 1;
    }
    
    printf("\nStarting GPU Analysis...\n");
    printf("   Text Length: %d\n", textLen);
    printf("   Word Length: %d\n\n", wordLen);
    
    // Allocate host memory
    char* h_text = (char*)malloc(textLen);
    char* h_word = (char*)malloc(wordLen);
    memcpy(h_text, text, textLen);
    memcpy(h_word, word, wordLen);
    
    // Allocate device memory
    char *d_text, *d_word;
    int *d_positions, *d_count;
    
    cudaMalloc(&d_text, textLen);
    cudaMalloc(&d_word, wordLen);
    cudaMalloc(&d_positions, textLen * sizeof(int));
    cudaMalloc(&d_count, sizeof(int));
    
    // Initialize device memory
    cudaMemset(d_count, 0, sizeof(int));
    cudaMemcpy(d_text, h_text, textLen, cudaMemcpyHostToDevice);
    cudaMemcpy(d_word, h_word, wordLen, cudaMemcpyHostToDevice);
    
    // Configure and launch kernel
    int threads = 256;
    int blocks = (textLen + threads - 1) / threads;
    
    printf(" Running CUDA Kernel...\n");
    printf("   Blocks: %d, Threads: %d\n\n", blocks, threads);
    
    findWordKernel<<<blocks, threads>>>(d_text, d_word, textLen, wordLen, d_positions, d_count);
    cudaDeviceSynchronize();
    
    // Copy results back
    int h_count;
    cudaMemcpy(&h_count, d_count, sizeof(int), cudaMemcpyDeviceToHost);
    
    int* h_positions = (int*)malloc(h_count * sizeof(int));
    cudaMemcpy(h_positions, d_positions, h_count * sizeof(int), cudaMemcpyDeviceToHost);
    
    // Display results
    printf("========================================\n");
    if (h_count > 0) {
        printf("PATTERN FOUND!\n");
        printf("========================================\n");
        printf("Total Occurrences: %d\n\n", h_count);
        for (int i = 0; i < h_count; i++) {
            printf("Match %d: '%s' at position %d\n", i + 1, word, h_positions[i]);
        }
    } else {
        printf("PATTERN NOT FOUND!\n");
        printf("========================================\n");
    }
    printf("\n");
    
    // Cleanup
    free(h_text);
    free(h_word);
    free(h_positions);
    cudaFree(d_text);
    cudaFree(d_word);
    cudaFree(d_positions);
    cudaFree(d_count);
    
    return 0;
}
