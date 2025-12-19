#include<stdio.h>
void diviser (int dividente ,int diviseur ,int quotient ,int reste){

    quotient=dividente/diviseur;

    reste = dividente % diviseur;

}
int main(){
    int a=17,b=5;
    int a,r;
    diviser(a,b,&q,&r);
    printf("%d",r);
    return 0;
}