#include<iostream>
using namespace std;

int stepcount = 0;
int fib(int n){
    stepcount++;
    if(n<=1)
    {
        return n;
    }
    else{
        return fib(n-1)+fib(n-2);
    }
   
}

int main()
{
    cout<<fib(5);
}

