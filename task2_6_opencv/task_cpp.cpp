#include <opencv2/opencv.hpp>
#include <iostream>

using namespace cv;
using namespace std;

int main() {
    // 读取原图
    Mat img = imread("test.jpg");
    if (img.empty()) {
        cout << "Error: 无法读取图片，请检查图片名字是否真的是 test.jpg" << endl;
        return -1;
    }
    cout << "图片读取成功，开始处理..." << endl;

    Mat gray;
    cvtColor(img, gray, COLOR_BGR2GRAY);
    imwrite("cpp_task2_gray.jpg", gray);

    Mat thresh;
    threshold(gray, thresh, 200, 255, THRESH_BINARY_INV);
    imwrite("cpp_task3_black_bg.jpg", thresh);

    vector<Mat> channels;
    split(img, channels);
    Mat zeros = Mat::zeros(img.rows, img.cols, CV_8UC1);
    vector<Mat> red_only = {zeros, zeros, channels[2]};
    Mat only_red_img;
    merge(red_only, only_red_img);
    imwrite("cpp_task4_red_only.jpg", only_red_img);

    Mat dilated;
    Mat kernel = getStructuringElement(MORPH_RECT, Size(15, 3));
    dilate(thresh, dilated, kernel);
    vector<vector<Point>> contours;
    findContours(dilated, contours, RETR_EXTERNAL, CHAIN_APPROX_SIMPLE);
    Mat img_contour = img.clone();
    drawContours(img_contour, contours, -1, Scalar(0, 255, 0), 2);
    imwrite("cpp_task5_contour.jpg", img_contour);

    Point2f center(img.cols / 2.0, img.rows / 2.0);
    Mat rot = getRotationMatrix2D(center, 45, 1.0);
    Mat rotated;
    warpAffine(img, rotated, rot, img.size());
    imwrite("cpp_task6_rotated.jpg", rotated);

    cout << "C++ 任务全部完成。" << endl;
    return 0;
}
