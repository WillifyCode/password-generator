//javascript error and error handling 
"use strict";

const makeError = () => {
    try{
        const name = "Philip";
        name = "David";
    } catch(err){
        console.log(err.stack)
        logNameError(err)
    }
}

makeError();

