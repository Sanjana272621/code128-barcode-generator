const preview = document.getElementById("preview");

const button = document.getElementById("generate");

button.onclick = async () => {

    const text = document.getElementById("text").value;

    const code_set = document.getElementById("codeset").value;

    const response = await fetch("/generate",{

        method:"POST",

        headers:{
            "Content-Type":"application/json"
        },

        body:JSON.stringify({

            text,
            code_set

        })

    });

    const data = await response.json();

    preview.innerHTML = data.svg;

};