// Exact obstruction certificates, no external dependencies.
// Run: node scripts/primitive_lift_obstruction.mjs
const bases=[
  {
    "p": 23,
    "base": [
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11
    ]
  },
  {
    "p": 29,
    "base": [
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14
    ]
  },
  {
    "p": 31,
    "base": [
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15
    ]
  },
  {
    "p": 37,
    "base": [
      1,
      2,
      3,
      4,
      5,
      6,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17,
      18
    ]
  },
  {
    "p": 41,
    "base": [
      1,
      3,
      4,
      7,
      10,
      11,
      12,
      13,
      16,
      18
    ]
  },
  {
    "p": 43,
    "base": [
      1,
      3,
      4,
      5,
      7,
      8,
      9,
      10,
      11,
      12,
      13,
      14
    ]
  },
  {
    "p": 47,
    "base": [
      1,
      2,
      3,
      5,
      8,
      9,
      11,
      12,
      13,
      14,
      15,
      20
    ]
  },
  {
    "p": 53,
    "base": [
      1,
      4,
      6,
      7,
      9,
      10,
      11,
      13,
      15,
      16,
      17,
      24,
      25
    ]
  },
  {
    "p": 59,
    "base": [
      1,
      3,
      4,
      5,
      9,
      10,
      11,
      12,
      14,
      15,
      16,
      17,
      19,
      23,
      26
    ]
  },
  {
    "p": 61,
    "base": [
      1,
      4,
      5,
      7,
      8,
      9,
      10,
      11,
      12,
      16,
      19,
      26
    ]
  },
  {
    "p": 67,
    "base": [
      1,
      2,
      5,
      7,
      9,
      11,
      12,
      13,
      16,
      25,
      29,
      30
    ]
  },
  {
    "p": 71,
    "base": [
      1,
      3,
      4,
      5,
      7,
      8,
      9,
      11,
      12,
      13,
      14,
      17,
      23,
      30
    ]
  },
  {
    "p": 73,
    "base": [
      1,
      2,
      3,
      4,
      5,
      7,
      9,
      10,
      11,
      12,
      13,
      14,
      15,
      16,
      17,
      19
    ]
  },
  {
    "p": 79,
    "base": [
      1,
      4,
      5,
      6,
      10,
      11,
      13,
      15,
      16,
      19,
      21,
      27,
      28,
      31,
      35,
      36
    ]
  }
];
function verify(p,base,m=20){
 const q=m*p;
 if(!Number.isSafeInteger(q)||q>1000000||m%p===0)throw Error("require p coprime to m");
 const S=[...new Set([1,...base.map(r=>m*r)])].sort((a,b)=>a-b);
 if(S.length>19||!S.includes(1)||S.some(v=>v%p===0))throw Error("invalid primitive set");
 // Pad with distinct positive speeds congruent to 1 mod q.
 for(let j=1;S.length<19;j++)S.push(1+j*q);
 for(let a=0;a<q;a++){
  if(!S.some(v=>{const r=(BigInt(a)*BigInt(v))%BigInt(q);return 20n*(r<BigInt(q)-r?r:BigInt(q)-r)<BigInt(q)}))throw Error("uncovered numerator "+a);
 }
 return {p,q,base_size:base.length,primitive_size:new Set([1,...base.map(r=>m*r)]).size,padded_speeds:S,checked_numerators:q,status:"EXACT_GRID_OBSTRUCTION"};
}
console.log(JSON.stringify(bases.map(({p,base})=>verify(p,base)),null,2));
