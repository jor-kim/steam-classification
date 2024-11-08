const fs = require("fs");
const csv = require("csv-stringify");
const { parse } = require("csv-parse");
const hltb = require('howlongtobeat');
const hltbService = new hltb.HowLongToBeatService();

var data = [];
var i = 0;

//hltbService.search('26800').then(result => console.log(result));
fs.createReadStream("./playtime_ip.csv")
    .pipe(parse({ delimiter: ",", from_line: 2 }))
    .on("data", function (row) {
        data.push(row);
    })
    .on("end", function () {
        console.log("finished");
        console.log(data.length);
        setResults(data[i]);
    })
    .on("error", function (error) {
        console.log(error.message);
    });

async function setResults(row) {
    if (i >= data.length) {
        console.log('are you runnign?');
        return;
    }
    hltbService.search(row[1]).then(function(searchResult){
        if (searchResult[0] != undefined) {
            hltbService.detail(searchResult[0].id).then(function(result){
                //console.log(result);
                row[11] = result.gameplayMain.toString();
                row[12] = result.gameplayMainExtra.toString();
                row[13] = result.gameplayCompletionist.toString();
                //console.log(row);
                csv.stringify([row], (err,output) => {
                    //console.log(output);
                    fs.appendFileSync('demoC.csv', output);
                    i++;
                    setResults(data[i]);
                    console.log(i);
                })
            });
        } else {
            console.log('aww fuck its empty isnt it');
            csv.stringify([row], (err,output) => {
                //console.log(output);
                fs.appendFileSync('demoC.csv', output);
                i++;
                setResults(data[i]);
                console.log(i);
            })
        }
    }); 
} 