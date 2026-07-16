const form = document.querySelector("form");

if(form){

    form.addEventListener("submit",function(){

        const btn=document.querySelector("button");

        btn.innerHTML='<i class="fa-solid fa-spinner fa-spin"></i> AI is Analyzing...';

        btn.disabled=true;

        btn.style.opacity="0.8";

    });

}