(()=>{
"use strict";

const world=document.querySelector(".quiet-world");
const fields=globalThis.QUIET_REFRACTION_FIELDS;
const prefersReduced=window.matchMedia("(prefers-reduced-motion: reduce)");
if(!world||!fields)return;

function decodeField(field){
  const bytes=Uint8Array.from(atob(field.data),character=>character.charCodeAt(0));
  const view=new DataView(bytes.buffer);
  const points=[];
  for(let offset=0;offset<bytes.length;offset+=8){
    points.push({
      x:view.getUint16(offset,true),
      y:view.getUint16(offset+2,true),
      r:bytes[offset+4],
      g:bytes[offset+5],
      b:bytes[offset+6],
      energy:bytes[offset+7]/255,
      phase:((view.getUint16(offset,true)*.037+view.getUint16(offset+2,true)*.021)%6.283)
    });
  }
  return points;
}

function fitCanvas(canvas,minimumRatio=1){
  const rect=canvas.getBoundingClientRect();
  const ratio=Math.min(Math.max(window.devicePixelRatio||1,minimumRatio),3);
  const width=Math.max(1,Math.round(rect.width*ratio));
  const height=Math.max(1,Math.round(rect.height*ratio));
  if(canvas.width!==width||canvas.height!==height){canvas.width=width;canvas.height=height}
  canvas.dataset.rasterScale=ratio.toFixed(2);
  return {width,height};
}

function stableSample(points,count,offset=0){
  if(points.length<=count)return points;
  return Array.from({length:count},(_,index)=>points[(index*37+offset*53)%points.length]);
}

function createFieldTexture(field,points){
  const canvas=document.createElement("canvas");
  canvas.width=field.width;
  canvas.height=field.height;
  const context=canvas.getContext("2d");
  const pixels=context.createImageData(field.width,field.height);
  let minX=field.width;
  let minY=field.height;
  let maxX=0;
  let maxY=0;
  for(const point of points){
    const offset=(point.y*field.width+point.x)*4;
    pixels.data[offset]=point.r;
    pixels.data[offset+1]=point.g;
    pixels.data[offset+2]=point.b;
    pixels.data[offset+3]=Math.max(34,Math.round(point.energy*255));
    minX=Math.min(minX,point.x);
    minY=Math.min(minY,point.y);
    maxX=Math.max(maxX,point.x);
    maxY=Math.max(maxY,point.y);
  }
  context.putImageData(pixels,0,0);
  return {
    canvas,
    bounds:{
      x:minX,
      y:minY,
      width:Math.max(1,maxX-minX+1),
      height:Math.max(1,maxY-minY+1)
    }
  };
}

function createIdentityApertureTexture(field,points,orientation){
  const horizontal=orientation==="horizontal";
  const alongSize=2048;
  const crossSize=192;
  const canvas=document.createElement("canvas");
  canvas.width=horizontal?alongSize:crossSize;
  canvas.height=horizontal?crossSize:alongSize;
  const context=canvas.getContext("2d");
  const crop=field.crop||{x:0,y:0,width:field.width,height:field.height};
  const bucketCount=128;
  const raw=Array.from({length:bucketCount},()=>({energy:0,weight:0,r:0,g:0,b:0,fold:0}));
  for(const point of points){
    const along=Math.max(0,Math.min(.9999,(point.x-crop.x)/crop.width));
    const bucket=raw[Math.floor(along*bucketCount)];
    const weight=.08+point.energy*point.energy;
    bucket.energy+=point.energy*weight;
    bucket.weight+=weight;
    bucket.r+=point.r*weight;
    bucket.g+=point.g*weight;
    bucket.b+=point.b*weight;
    bucket.fold+=(((point.y-crop.y)/crop.height)-.5)*weight;
  }
  const profile=raw.map((_,index)=>{
    const merged={energy:0,weight:0,r:0,g:0,b:0,fold:0};
    for(let offset=-5;offset<=5;offset+=1){
      const source=raw[Math.max(0,Math.min(bucketCount-1,index+offset))];
      const kernel=Math.exp(-(offset*offset)/12);
      merged.energy+=source.energy*kernel;
      merged.weight+=source.weight*kernel;
      merged.r+=source.r*kernel;
      merged.g+=source.g*kernel;
      merged.b+=source.b*kernel;
      merged.fold+=source.fold*kernel;
    }
    const weight=Math.max(.0001,merged.weight);
    return {energy:merged.energy/weight,r:merged.r/weight,g:merged.g/weight,b:merged.b/weight,fold:merged.fold/weight};
  });
  const maxEnergy=Math.max(.001,...profile.map(sample=>sample.energy));
  for(const sample of profile)sample.energy=Math.pow(sample.energy/maxEnergy,.58);
  const project=point=>{
    const along=Math.max(0,Math.min(alongSize-1,((point.x-crop.x)/crop.width)*alongSize));
    const fold=((point.y-crop.y)/crop.height)-.5;
    const cross=crossSize*.5+fold*crossSize*.18;
    return horizontal?{x:along,y:cross}:{x:cross,y:along};
  };
  const pathForOffset=offset=>{
    const path=new Path2D();
    profile.forEach((sample,index)=>{
      const along=(index/(profile.length-1))*alongSize;
      const cross=crossSize*.5+sample.fold*crossSize*.2+offset;
      const x=horizontal?along:cross;
      const y=horizontal?cross:along;
      if(index===0)path.moveTo(x,y);else path.lineTo(x,y);
    });
    return path;
  };
  const energyGradient=()=>{
    const gradient=horizontal?context.createLinearGradient(0,0,alongSize,0):context.createLinearGradient(0,0,0,alongSize);
    for(let index=0;index<profile.length;index+=4){
      const sample=profile[index];
      const lift=.18+sample.energy*.52;
      const red=Math.round((sample.r||226)+(248-(sample.r||226))*lift);
      const green=Math.round((sample.g||207)+(242-(sample.g||207))*lift);
      const blue=Math.round((sample.b||166)+(231-(sample.b||166))*lift);
      gradient.addColorStop(index/(profile.length-1),`rgba(${red},${green},${blue},${.18+sample.energy*.82})`);
    }
    gradient.addColorStop(1,"rgba(117,207,216,.18)");
    return gradient;
  };
  context.save();
  context.globalCompositeOperation="screen";
  context.lineCap="round";
  context.lineJoin="round";
  context.strokeStyle=energyGradient();
  context.globalAlpha=.34;
  context.lineWidth=crossSize*.13;
  context.filter=`blur(${crossSize*.07}px)`;
  context.stroke(pathForOffset(0));
  context.globalAlpha=.66;
  context.lineWidth=crossSize*.052;
  context.filter=`blur(${crossSize*.018}px)`;
  context.stroke(pathForOffset(0));
  context.globalAlpha=.9;
  context.lineWidth=crossSize*.016;
  context.filter="none";
  context.stroke(pathForOffset(0));
  context.globalAlpha=.42;
  context.strokeStyle="rgba(117,207,216,.88)";
  context.lineWidth=crossSize*.009;
  context.stroke(pathForOffset(crossSize*.018));
  context.globalAlpha=.055;
  context.fillStyle="rgb(244,238,223)";
  for(const point of stableSample(points,360,orientation==="horizontal"?3:9)){
    const position=project(point);
    context.beginPath();
    context.arc(position.x,position.y,.7+point.energy*1.7,0,Math.PI*2);
    context.fill();
  }
  context.restore();
  return {canvas,bounds:{x:0,y:0,width:canvas.width,height:canvas.height},project,quality:"continuous-v22-profile-2048"};
}

function drawLayeredTexture(context,texture,rect,opacity){
  if(opacity<=.002)return;
  const source=texture.canvas||texture;
  const bounds=texture.bounds||{x:0,y:0,width:source.width,height:source.height};
  const draw=()=>context.drawImage(
    source,
    bounds.x,bounds.y,bounds.width,bounds.height,
    rect.x,rect.y,rect.width,rect.height
  );
  context.save();
  context.globalCompositeOperation="screen";
  context.imageSmoothingEnabled=true;
  context.imageSmoothingQuality="high";
  context.globalAlpha=opacity*.24;
  context.filter=`blur(${Math.max(2,Math.min(rect.width,rect.height)*.11)}px)`;
  draw();
  context.globalAlpha=opacity*.68;
  context.filter="blur(.65px)";
  draw();
  context.globalAlpha=opacity*.9;
  context.filter="none";
  draw();
  context.restore();
}

function drawApertureSource(context,rect,opacity,accent){
  if(opacity<=.002)return;
  const horizontal=rect.width>=rect.height;
  const [accentRed,accentGreen,accentBlue]=accent;
  const cross=Math.max(3,Math.min(rect.width,rect.height));
  const path=new Path2D();
  let gradient;
  if(horizontal){
    const y=rect.y+rect.height*.58;
    path.moveTo(rect.x+rect.width*.025,y);
    path.quadraticCurveTo(rect.x+rect.width*.52,y-rect.height*.025,rect.x+rect.width*.975,y);
    gradient=context.createLinearGradient(rect.x,y,rect.x+rect.width,y);
  }else{
    const x=rect.x+rect.width*.5;
    path.moveTo(x,rect.y+rect.height*.025);
    path.quadraticCurveTo(x+rect.width*.025,rect.y+rect.height*.52,x,rect.y+rect.height*.975);
    gradient=context.createLinearGradient(x,rect.y,x,rect.y+rect.height);
  }
  gradient.addColorStop(0,"rgba(0,0,0,0)");
  gradient.addColorStop(.08,`rgba(${accentRed},${accentGreen},${accentBlue},.28)`);
  gradient.addColorStop(.34,"rgba(226,207,166,.72)");
  gradient.addColorStop(.5,"rgba(248,244,233,1)");
  gradient.addColorStop(.66,"rgba(117,207,216,.76)");
  gradient.addColorStop(.92,`rgba(${accentRed},${accentGreen},${accentBlue},.22)`);
  gradient.addColorStop(1,"rgba(0,0,0,0)");
  context.save();
  context.globalCompositeOperation="screen";
  context.lineCap="round";
  context.lineJoin="round";
  context.strokeStyle=gradient;
  context.globalAlpha=opacity*.28;
  context.lineWidth=Math.max(3.4,cross*.26);
  context.filter=`blur(${Math.max(1.4,cross*.11)}px)`;
  context.stroke(path);
  context.globalAlpha=opacity*.62;
  context.lineWidth=Math.max(1.8,cross*.095);
  context.filter=`blur(${Math.max(.4,cross*.025)}px)`;
  context.stroke(path);
  context.globalAlpha=opacity*.96;
  context.lineWidth=Math.max(.8,cross*.032);
  context.filter="none";
  context.stroke(path);
  context.restore();
}

function pointInRect(point,texture,rect){
  const bounds=texture.bounds;
  const sourcePoint=texture.project?texture.project(point):point;
  return {
    x:rect.x+((sourcePoint.x-bounds.x)/bounds.width)*rect.width,
    y:rect.y+((sourcePoint.y-bounds.y)/bounds.height)*rect.height
  };
}

function isReduced(){return world.dataset.motionGate==="static"||prefersReduced.matches||world.classList.contains("reduce-motion")}
function isIdentityReduced(){return world.dataset.identityMotion!=="speech-preview"||prefersReduced.matches||world.classList.contains("reduce-motion")}

const revealLightTuning=[
  ["signal-focus",{key:"focus",before:10,after:14}],
  ["signal-projects",{key:"projects",before:12,after:16}],
  ["signal-memory",{key:"memory",before:11,after:14}],
  ["signal-system",{key:"system",before:14,after:10}],
  ["signal-approvals",{key:"approvals",before:14,after:10}],
  ["signal-ai",{key:"ai",before:14,after:10}],
  ["signal-capabilities",{key:"capabilities",before:12,after:18}],
  ["signal-owner",{key:"owner",before:18,after:12}],
  ["signal-activity",{key:"activity",before:16,after:12}],
  ["signal-appearance",{key:"appearance",before:14,after:14}]
];

function lightTuning(signal){
  return revealLightTuning.find(([className])=>signal.classList.contains(className))?.[1]||{key:"default",before:12,after:12};
}

function labelLightRect(signal,canvas,width,height){
  const label=signal.querySelector("span");
  const signalRect=signal.getBoundingClientRect();
  const labelRect=label.getBoundingClientRect();
  const tuning=lightTuning(signal);
  const scaleX=width/Math.max(1,signalRect.width);
  const scaleY=height/Math.max(1,signalRect.height);
  const before=tuning.before*scaleX;
  const after=tuning.after*scaleX;
  const x=Math.max(4,(labelRect.left-signalRect.left)*scaleX-before);
  const availableWidth=Math.max(24,width-x-4);
  const targetWidth=Math.min(availableWidth,labelRect.width*scaleX+before+after);
  const targetHeight=Math.max(12,Math.min(24,18*scaleY));
  const desiredY=(labelRect.bottom-signalRect.top+3)*scaleY-targetHeight*.32;
  const y=Math.max(3,Math.min(height-targetHeight-3,desiredY));
  canvas.dataset.lightTarget=`${Math.round(x)},${Math.round(y)},${Math.round(targetWidth)},${Math.round(targetHeight)}`;
  canvas.dataset.lightKey=tuning.key;
  canvas.dataset.lightCoverage=(targetWidth/Math.max(1,labelRect.width*scaleX)).toFixed(3);
  return {x,y,width:targetWidth,height:targetHeight};
}

function initTrademark(){
  const canvas=document.querySelector("[data-trademark-refraction]");
  if(!canvas)return;
  const source=fields.central;
  const crop=source.crop;
  const particles=decodeField(source);
  const stateEnergy={
    idle:{amplitude:.12,intensity:.48,speed:.18,resonant:false},
    dictating:{amplitude:.62,intensity:.76,speed:.52,resonant:true},
    conversation:{amplitude:.92,intensity:.84,speed:.84,resonant:true},
    processing:{amplitude:.82,intensity:.92,speed:.7,resonant:false},
    speaking:{amplitude:1,intensity:.92,speed:1,resonant:true},
    warning:{amplitude:.28,intensity:.84,speed:.24,resonant:false}
  };
  const started=performance.now();
  canvas.dataset.refractionStatus="ready";
  canvas.dataset.refractionSource="v22-pre-extracted-field";
  canvas.dataset.particlePlane="illuminated-fold-foreground";

  // Only the particles caught by the slit's light may move.  The field is
  // deliberately limited to the material in front of the slit / fold, never
  // the dark space behind the identity mark.
  function isIlluminatedFold(x,y,width,height){
    const nx=x/Math.max(1,width);
    const ny=y/Math.max(1,height);
    const underLeftArc=ny>=.19+Math.max(0,.34-nx)*.82;
    // The bright diagonal edge is the slit boundary.  Its right side is
    // background space, even when a source sample exists there.
    const beforeOuterEdge=nx<=.44 && ny>=.19 && ny<=.79;
    const underRightFold=nx<.31||ny>=1.72*nx-.355;
    return underLeftArc&&beforeOuterEdge&&underRightFold;
  }

  function foregroundFoldPosition(particle,width,height){
    // Re-project the accepted v22 particle palette onto the material-facing
    // side of the slit.  The light edge runs from the ivory apex down toward
    // the cyan tail; depth is always pulled left of that edge.
    const fract=value=>value-Math.floor(value);
    // Keep the v22 colour/energy samples, but distribute them over the full
    // illuminated face rather than preserving a background-space cluster
    // from the extraction rectangle.
    const along=.035+.93*fract(Math.sin(particle.x*12.9898+particle.y*78.233)*43758.5453);
    const depth=.08+.82*fract(Math.sin(particle.x*39.3467+particle.y*11.1351)*24634.6345);
    const edgeX=.265+along*.31;
    const edgeY=.19+along*.58;
    return {
      x:(edgeX-(.075+along*.135)*(.12+depth*.88))*width,
      y:(edgeY+(depth-.5)*(.05+along*.04))*height,
      along,
      depth
    };
  }

  function render(now){
    const {width,height}=fitCanvas(canvas);
    const context=canvas.getContext("2d");
    const state=stateEnergy[world.dataset.worldState]||stateEnergy.idle;
    const reduced=isIdentityReduced();
    const time=(now-started)/1000;
    const vocalPulse=state.resonant?(.42+.58*Math.pow(Math.sin(time*4.6),2)):1;
    const flowAmplitude=reduced?0:state.amplitude*(state.resonant?26:11)*vocalPulse;
    canvas.dataset.particleMotion=state.resonant&&!reduced?"speech-resonance-preview":"still";
    canvas.dataset.particleState=world.dataset.worldState||"idle";
    context.clearRect(0,0,width,height);
    context.globalCompositeOperation="screen";
    for(const particle of particles){
      const base=foregroundFoldPosition(particle,width,height);
      const baseX=base.x;
      const baseY=base.y;
      const phase=time*state.speed*5+particle.phase*2.4+base.along*3;
      // The particle rides the illuminated material: mostly along the
      // diagonal light path with only a restrained cross-fold sway.
      const streamX=Math.sin(phase)*flowAmplitude*(.06+particle.energy*.17);
      const streamY=Math.cos(phase*1.24)*flowAmplitude*(.28+particle.energy*.48);
      if(!isIlluminatedFold(baseX,baseY,width,height))continue;
      const x=baseX+streamX;
      const y=baseY+streamY;
      const alpha=(.05+particle.energy*.3)*state.intensity*(state.resonant?(.72+vocalPulse*.28):1);
      const size=.8+particle.energy*2.2+(state.resonant?particle.energy*.7*vocalPulse:0);
      context.fillStyle=`rgba(${particle.r},${particle.g},${particle.b},${alpha})`;
      context.beginPath();
      context.arc(x,y,size,0,Math.PI*2);
      context.fill();
      if(state.resonant&&particle.energy>.56){
        context.fillStyle=`rgba(${particle.r},${particle.g},${particle.b},${alpha*.26})`;
        context.fillRect(x-streamX*.56,y-streamY*.56,Math.max(1,size*.7),Math.max(1,size*.7));
      }
    }
    context.globalCompositeOperation="source-over";
    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);
}

function initRevealSignals(){
  const signals=[...document.querySelectorAll(".reveal-signal")];
  if(!signals.length)return;
  const identityPoints=decodeField(fields.central);
  const verticalTexture=createIdentityApertureTexture(fields.central,identityPoints,"vertical");
  const horizontalTexture=createIdentityApertureTexture(fields.central,identityPoints,"horizontal");
  const accents=[[95,158,184],[135,102,171],[190,126,71],[170,84,82],[83,154,111]];

  signals.forEach((signal,index)=>{
    const canvas=document.createElement("canvas");
    canvas.className="reveal-refraction";
    canvas.setAttribute("aria-hidden","true");
    signal.prepend(canvas);
    const bottom=signal.classList.contains("signal-appearance");
    const sourcePoints=stableSample(identityPoints,420,index);
    const targetPoints=stableSample(identityPoints,420,index+11);
    const accent=accents[index%accents.length];
    let progress=bottom?1:0;
    let target=progress;
    let last=performance.now();
    let renderHandle=0;
    signal.dataset.refractionStatus="ready";
    signal.dataset.refractionSource="v22-accepted-identity-directional-field";
    const queueRender=()=>{if(!renderHandle)renderHandle=requestAnimationFrame(render)};
    const activate=()=>{target=1;queueRender()};
    const deactivate=()=>{target=bottom?1:0;queueRender()};
    signal.addEventListener("pointerenter",activate);
    signal.addEventListener("pointerleave",deactivate);
    signal.addEventListener("focus",activate);
    signal.addEventListener("blur",deactivate);

    function render(now){
      renderHandle=0;
      const {width,height}=fitCanvas(canvas,2);
      const context=canvas.getContext("2d");
      const reduced=isReduced();
      canvas.dataset.renderMode=reduced?"event-driven-static":"continuous";
      const elapsed=Math.min(40,now-last);
      last=now;
      progress=reduced?target:progress+(target-progress)*Math.min(1,elapsed/260);
      const sideRight=signal.matches(".signal-system,.signal-approvals,.signal-ai,.signal-owner,.signal-activity");
      const flow=progress*progress*(3-2*progress);
      canvas.dataset.refractionFlow=flow.toFixed(3);
      context.clearRect(0,0,width,height);
      const verticalRect={
        x:(sideRight ? .9 : .1)*width-Math.max(8,width*.027),
        y:height*.045,
        width:Math.max(16,width*.054),
        height:height*.91
      };
      const horizontalRect=labelLightRect(signal,canvas,width,height);
      if(!bottom){
        drawLayeredTexture(context,verticalTexture,verticalRect,.46*(1-flow));
        drawApertureSource(context,verticalRect,.34*(1-flow),accent);
      }
      drawLayeredTexture(context,horizontalTexture,horizontalRect,(bottom?.78:.92)*flow);
      drawApertureSource(context,horizontalRect,(bottom?.68:.82)*flow,accent);
      context.globalCompositeOperation="screen";
      for(let pointIndex=0;pointIndex<sourcePoints.length;pointIndex+=1){
        const start=sourcePoints[pointIndex];
        const end=targetPoints[pointIndex%targetPoints.length];
        const startPosition=pointInRect(start,bottom?horizontalTexture:verticalTexture,bottom?horizontalRect:verticalRect);
        const endPosition=pointInRect(end,horizontalTexture,horizontalRect);
        const x=startPosition.x+(endPosition.x-startPosition.x)*flow;
        const y=startPosition.y+(endPosition.y-startPosition.y)*flow;
        const particle=flow>.48?end:start;
        const tint=.08*(1-particle.energy);
        const r=Math.round(particle.r*(1-tint)+accent[0]*tint);
        const g=Math.round(particle.g*(1-tint)+accent[1]*tint);
        const b=Math.round(particle.b*(1-tint)+accent[2]*tint);
        const alpha=.008+particle.energy*.036;
        const radius=.28+particle.energy*.46;
        context.fillStyle=`rgba(${r},${g},${b},${alpha})`;
        context.beginPath();
        context.arc(x,y,radius,0,Math.PI*2);
        context.fill();
      }
      context.globalCompositeOperation="source-over";
      if(!reduced)queueRender();
    }
    new ResizeObserver(queueRender).observe(signal);
    queueRender();
  });
}

function initCompactRefraction(canvas){
  if(!canvas)return;
  const widgetPoints=decodeField(fields.central);
  const texture=createFieldTexture(fields.central,widgetPoints);
  const particles=stableSample(widgetPoints,420,7);
  const started=performance.now();
  canvas.dataset.refractionStatus="ready";
  canvas.dataset.refractionSource="v22-accepted-identity-field-no-text";
  function render(now){
    const {width,height}=fitCanvas(canvas);
    const context=canvas.getContext("2d");
    const state=document.querySelector("[data-widget]")?.dataset.widgetState||"idle";
    const energy={idle:.44,working:.82,speaking:.7,paused:.26,sleep:.16}[state]??.44;
    const reduced=isReduced();
    const time=(now-started)/1000;
    context.clearRect(0,0,width,height);
    const identityRect={x:width*.02,y:height*.04,width:width*.96,height:height*.92};
    drawLayeredTexture(context,texture,identityRect,.42+energy*.48);
    context.globalCompositeOperation="screen";
    for(const particle of particles){
      const position=pointInRect(particle,texture,identityRect);
      const drift=reduced?0:Math.sin(time*(.24+energy*.4)+particle.phase)*energy*.6;
      const alpha=.02+particle.energy*energy*.12;
      context.fillStyle=`rgba(${particle.r},${particle.g},${particle.b},${alpha})`;
      context.fillRect(position.x,position.y+drift,.6+particle.energy*1.4,.6+particle.energy*1.4);
    }
    context.globalCompositeOperation="source-over";
    requestAnimationFrame(render);
  }
  requestAnimationFrame(render);
}

function initSurfaceRefractions(){
  const identityPoints=decodeField(fields.central);
  const verticalTexture=createIdentityApertureTexture(fields.central,identityPoints,"vertical");
  const horizontalTexture=createIdentityApertureTexture(fields.central,identityPoints,"horizontal");
  const definitions=[
    {selector:".environment-header button,.search-light,.workspace-actions button,.project-intents button,.generic-workspace>button,.communication-modes button,.a11y-controls button,.context-close,.search-result,.search-reveal>button,.widget-modes button,.widget-quick-menu button,.widget-quick-toggle,.intent-dialog button",edges:["bottom"]},
    {selector:".workspace",edges:["right"],permanent:true},
    {selector:".workspace-origin,.project-detail,.generic-workspace,.conversation-history,.communication-surface form,.context-layer,.widget-history,.widget-compose,.widget-recall",edges:["left"],permanent:true},
    {selector:".focus-whisper>button,.project-detail,.project-progress i,.task-flow li,.search-reveal",edges:["top"],permanent:true},
    {selector:".project-stream,.search-input-shell",edges:["bottom"],permanent:true},
    {selector:".quiet-widget",edges:["right","bottom"],permanent:true},
    {selector:".widget-quick-menu",edges:["right"],permanent:true},
    {selector:".intent-dialog",edges:["top","right","bottom","left"],permanent:true},
    {selector:".state-trigger span,.widget-close",edges:["left"]},
    {selector:".edge-signal",edges:["left"],permanent:true}
  ];
  const canvases=new Set();

  function paint(canvas){
    const {width,height}=fitCanvas(canvas,2);
    const context=canvas.getContext("2d");
    const edge=canvas.dataset.refractionEdge;
    const horizontal=edge==="top"||edge==="bottom";
    const texture=horizontal?horizontalTexture:verticalTexture;
    context.clearRect(0,0,width,height);
    drawLayeredTexture(context,texture,{x:1,y:1,width:Math.max(1,width-2),height:Math.max(1,height-2)},.72);
    drawApertureSource(context,{x:1,y:1,width:Math.max(1,width-2),height:Math.max(1,height-2)},.44,[113,190,197]);
  }

  function attach(host,edge,permanent){
    if(host.querySelector(`:scope > .surface-refraction[data-refraction-edge="${edge}"]`))return;
    host.classList.add("refraction-host");
    if(getComputedStyle(host).position==="static")host.classList.add("refraction-host-static");
    const canvas=document.createElement("canvas");
    canvas.className=`surface-refraction surface-refraction-${edge}${permanent?" is-permanent":""}`;
    canvas.dataset.refractionEdge=edge;
    canvas.dataset.refractionSource="v22-accepted-identity-directional-field";
    canvas.dataset.refractionQuality="continuous-v22-profile-2048";
    canvas.setAttribute("aria-hidden","true");
    host.append(canvas);
    canvases.add(canvas);
    resizeObserver.observe(canvas);
    requestAnimationFrame(()=>paint(canvas));
  }

  function scan(root=document){
    for(const definition of definitions){
      const hosts=[];
      if(root instanceof Element&&root.matches(definition.selector))hosts.push(root);
      hosts.push(...root.querySelectorAll(definition.selector));
      for(const host of hosts){
        for(const edge of definition.edges)attach(host,edge,definition.permanent);
      }
    }
  }

  const resizeObserver=new ResizeObserver(entries=>{
    for(const entry of entries)paint(entry.target);
  });
  const mutationObserver=new MutationObserver(records=>{
    for(const record of records){
      if(record.type==="childList")for(const node of record.addedNodes)if(node instanceof Element)scan(node);
      if(record.type==="attributes"&&record.target instanceof Element){
        for(const canvas of record.target.querySelectorAll(":scope > .surface-refraction"))paint(canvas);
      }
    }
  });
  scan();
  mutationObserver.observe(world,{subtree:true,childList:true,attributes:true,attributeFilter:["class","hidden","open","aria-pressed","aria-current"]});
  window.addEventListener("resize",()=>{for(const canvas of canvases)paint(canvas)});
}

initTrademark();
initRevealSignals();
initCompactRefraction(document.querySelector("[data-widget-refraction]"));
initCompactRefraction(document.querySelector("[data-widget-recall-refraction]"));
initCompactRefraction(document.querySelector("[data-header-widget-refraction]"));
initSurfaceRefractions();
})();
