const express = require('express');

const app = express();

app.get('/usuarios', (req, res) => {

    res.json([
        {
            id: 1,
            nombre: "Juan"
        },
        {
            id: 2,
            nombre: "Maria"
        }
    ]);

});

app.listen(3000, () => {

    console.log('API funcionando');

});
