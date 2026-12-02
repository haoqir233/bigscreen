const { createCanvas, loadImage, registerFont } = require('canvas');
const fs = require('fs');

async function addWatermark() {
    const inputPath = '/Users/huqirui/code_Repository/haoqir233.github.io-bigscreen/img/threebg.2e866cd0.png';
    const outputPath = '/Users/huqirui/code_Repository/haoqir233.github.io-bigscreen/img/threebg.2e866cd0_watermarked.png';

    // 加载图片
    const image = await loadImage(inputPath);
    const width = image.width;
    const height = image.height;

    // 创建画布
    const canvas = createCanvas(width, height);
    const ctx = canvas.getContext('2d');

    // 绘制原图
    ctx.drawImage(image, 0, 0);

    // 尝试注册中文字体
    try {
        registerFont('/System/Library/Fonts/PingFang.ttc', { family: 'PingFang' });
        ctx.font = '72px "PingFang", sans-serif';
    } catch (e) {
        console.log('使用默认字体');
        ctx.font = '72px sans-serif';
    }

    // 设置半透明白色
    ctx.fillStyle = 'rgba(255, 255, 255, 0.5)';

    // 绘制文字（居中）
    const text = '不方便展示';
    const metrics = ctx.measureText(text);
    const textWidth = metrics.width;
    const textHeight = 72; // 近似值

    const x = (width - textWidth) / 2;
    const y = (height - textHeight) / 2 + 60; // 微调垂直位置

    ctx.fillText(text, x, y);

    // 保存图片
    const buffer = canvas.toBuffer('image/png');
    fs.writeFileSync(outputPath, buffer);

    console.log(`水印已添加，保存至: ${outputPath}`);
}

addWatermark().catch(console.error);
